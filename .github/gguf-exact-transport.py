"""Reproduce the public F16 release byte-for-byte from its verified stock base.

This is a lossless upload transport only. The distributed files are native GGUF.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np


BASE_SHA = 'dd924a11b4c220f385b51ffa522daea7c9f3d850e31b162bb5661df483c6d3ee'
FILES = {
    'Ketupa-EDA-Lite-1.5B-F16-00001-of-00004.gguf': (781032672, '03b373606316bf7ed2883cf2c251dc1e6ca241fb36c05ee73dfe03fb87a2fee6'),
    'Ketupa-EDA-Lite-1.5B-F16-00002-of-00004.gguf': (776377920, 'f44ac7e55982252d34b9b088826d34dc53dd5ef22f143dc7fd75c8a549f5cb92'),
    'Ketupa-EDA-Lite-1.5B-F16-00003-of-00004.gguf': (777171648, 'eb3f8aef3e67c6354da2c668ab5a903faacca8025284e68e60b1d27be4fe140f'),
    'Ketupa-EDA-Lite-1.5B-F16-00004-of-00004.gguf': (759089920, 'c59fdb61fc7cec60175f6b5d3eee499b87f7a78325e453ce3fd09780f93bad23'),
}
LAYER = {'attn_norm': 'input_layernorm', 'ffn_norm': 'post_attention_layernorm',
         'ffn_down': 'mlp.down_proj', 'ffn_gate': 'mlp.gate_proj', 'ffn_up': 'mlp.up_proj',
         'attn_k': 'self_attn.k_proj', 'attn_q': 'self_attn.q_proj', 'attn_v': 'self_attn.v_proj',
         'attn_output': 'self_attn.o_proj'}
CHUNK = 1_048_576


def sha(path):
    with path.open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()


def baseline(path):
    if sha(path) != BASE_SHA:
        raise ValueError('Stock base checksum mismatch')
    data = np.memmap(path, dtype='u1', mode='r')
    size, = struct.unpack('<Q', data[:8])
    header = json.loads(data[8:8 + size].tobytes())
    positions = 8 + size
    return {key: data[positions + v['data_offsets'][0]:positions + v['data_offsets'][1]].view('<u2')
            for key, v in header.items() if key != '__metadata__' and v['dtype'] == 'BF16'}


def base_key(name):
    special = {'token_embd.weight': 'model.embed_tokens.weight', 'output_norm.weight': 'model.norm.weight'}
    if name in special:
        return special[name]
    m = re.fullmatch(r'blk\.(\d+)\.(\w+)\.(weight|bias)', name)
    if not m:
        raise ValueError('Unexpected tensor name')
    layer, kind, part = m.groups()
    return f'model.layers.{layer}.{LAYER[kind]}.{part}'


def values(bits, width):
    words = bits.astype('<u4') << 16
    return words if width == 4 else words.view('<f4').astype('<f2').view('<u2')


def encode(base, source, archive, module):
    sys.path.insert(0, str(module))
    from gguf import GGUFReader
    files = {}
    with ZipFile(archive, 'x', ZIP_DEFLATED, compresslevel=3) as out:
        for index, (name, (size, digest)) in enumerate(FILES.items()):
            path = source / name
            if path.stat().st_size != size or sha(path) != digest:
                raise ValueError('GGUF staging checksum mismatch')
            data = np.memmap(path, dtype='u1', mode='r')
            reader = GGUFReader(path, 'r')
            records, cursor = [], 0

            def gap(end):
                if end > cursor:
                    entry = f'{index:02d}-{len(records):04d}'
                    out.writestr(entry, data[cursor:end].tobytes())
                    records.append([entry, end - cursor])

            for tensor in sorted(reader.tensors, key=lambda item: item.data_offset):
                start, count = int(tensor.data_offset), int(tensor.n_bytes)
                gap(start)
                key = base_key(tensor.name)
                width = {'F16': 2, 'F32': 4}[tensor.tensor_type.name]
                stock = base[key]
                if start < cursor or count != len(stock) * width or start + count > size:
                    raise ValueError('Unexpected tensor layout')
                entry = f'{index:02d}-{len(records):04d}'
                records.append([entry, count, key, width])
                unsigned, signed = np.dtype(f'<u{width}'), np.dtype(f'<i{width}')
                correct = data[start:start + count].view(unsigned)
                with out.open(entry, 'w') as stream:
                    for first in range(0, len(stock), CHUNK):
                        chunk = slice(first, first + CHUNK)
                        diff = (correct[chunk] - values(stock[chunk], width)).view(signed)
                        zigzag = ((diff << 1) ^ (diff >> (width * 8 - 1))).view(unsigned)
                        stream.write(zigzag.view('u1').reshape(-1, width).T.tobytes())
                cursor = start + count
            gap(size)
            files[name] = records
            print(f'Encoded approved {name}', flush=True)
        out.writestr('manifest.json', json.dumps(files, separators=(',', ':')).encode())


def restore(base, archive, destination):
    destination.mkdir(parents=True, exist_ok=True)
    with ZipFile(archive) as inp:
        if inp.getinfo('manifest.json').file_size > 64 * 1024:
            raise ValueError('Manifest is too large')
        manifest = json.loads(inp.read('manifest.json'))
        if set(manifest) != FILES.keys():
            raise ValueError('Wrong GGUF names')
        for name, (size, digest) in FILES.items():
            partial = destination / (name + '.pending')
            output = destination / name
            if output.exists():
                raise FileExistsError(output)
            records = manifest[name]
            if sum(r[1] for r in records) != size:
                raise ValueError('Unexpected reconstructed size')
            hasher = hashlib.sha256()
            with partial.open('xb') as out:
                for entry, count, *tensor in records:
                    if inp.getinfo(entry).file_size != count:
                        raise ValueError('Unexpected transport record size')
                    if not tensor:
                        if count > 16 * 1024 * 1024:
                            raise ValueError('Unexpected metadata size')
                        payload = inp.read(entry)
                        out.write(payload)
                        hasher.update(payload)
                        continue
                    key, width = tensor
                    stock = base[key]
                    if width not in (2, 4) or count != len(stock) * width:
                        raise ValueError('Unexpected transport tensor shape')
                    with inp.open(entry) as stream:
                        for first in range(0, len(stock), CHUNK):
                            chunk = stock[first:first + CHUNK]
                            packed = stream.read(len(chunk) * width)
                            vector = np.frombuffer(packed, dtype='u1').reshape(width, -1).T.copy()
                            zigzag = vector.view(f'<u{width}').reshape(-1)
                            diff = (zigzag >> 1) ^ (0 - (zigzag & 1))
                            payload = (values(chunk, width) + diff).tobytes()
                            out.write(payload)
                            hasher.update(payload)
            if hasher.hexdigest() != digest:
                raise ValueError('Restored GGUF does not match the approved original')
            partial.rename(output)
            print(f'Restored and verified {name}', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('encode', 'restore'))
    parser.add_argument('--base', required=True, type=Path)
    parser.add_argument('--archive', required=True, type=Path)
    parser.add_argument('--directory', required=True, type=Path)
    parser.add_argument('--gguf-module', type=Path)
    args = parser.parse_args()
    base = baseline(args.base)
    if args.mode == 'encode':
        if not args.gguf_module:
            parser.error('Encoding needs the GGUF reader')
        encode(base, args.directory, args.archive, args.gguf_module)
    else:
        restore(base, args.archive, args.directory)
