# Ketupa-EDA-Lite-1.5B

[中文](README.md) · [GitHub download](https://github.com/Shallot-2009/Ketupa-EDA-Lite-1.5B/releases/tag/v2026.12.16) · [Model card](MODEL_CARD.md)

An EDA assistant customized by **hongbo.li** from [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct). Use it for standalone chat or as a read-only advisor for Ketupa workflows, CIR netlist drafts, layout review, and SI/PI questions. It does not run solvers or certify engineering results.

## Download and deploy

Download all four `Ketupa-EDA-Lite-1.5B-F16-0000*-of-00004.gguf` files from [GitHub Releases](https://github.com/Shallot-2009/Ketupa-EDA-Lite-1.5B/releases/tag/v2026.12.16). Put them in one directory; [llama.cpp](https://github.com/ggml-org/llama.cpp/releases) discovers the other shards when you pass the first one. The full F16 weights total about 3.09 GB. Verify the files against `GGUF-SHA256SUMS` from the release. If not all GitHub assets are listed, use the [official single-file GGUF](https://asen-tech.com/v1/product/model) and put its path after `-m`.

Standalone chat:

```sh
llama-cli -m Ketupa-EDA-Lite-1.5B-F16-00001-of-00004.gguf -cnv -c 4096 -n 512
```

As an advisor, run a local OpenAI-compatible endpoint:

```sh
llama-server -m Ketupa-EDA-Lite-1.5B-F16-00001-of-00004.gguf --alias Ketupa-EDA-Lite-1.5b --host 127.0.0.1 --port 8080 -c 4096
```

Use base URL `http://127.0.0.1:8080/v1` and model ID `Ketupa-EDA-Lite-1.5b`. The primary agent can call [`examples/chat.py`](examples/chat.py) for scoped questions and validate the output itself. On Windows, use `./llama-cli.exe` or `./llama-server.exe` if the binaries are not on PATH. See [deployment notes](DEPLOYMENT.md) for download, checksums, GPU options, and the hosted endpoint.

## License and scope

[Apache-2.0](LICENSE) applies to the published derivative weights and examples; see [NOTICE](NOTICE). The model is a text advisor. The release does not include private training data, retrieval indexes, the production service, Ketupa Runtime, or third-party solvers. Cite this release and the [Qwen2.5 Technical Report](https://arxiv.org/abs/2412.15115) where applicable.
