# Ketupa-EDA-Lite-1.5B 部署手册

同一套权重可用于命令行对话或本机 API。模型不要求联网激活，不需要安装 Ketupa 仿真内核。调用真实 CAD/求解软件是单独步骤。

## 1. 下载与校验

1. 打开 [GitHub Release](https://github.com/Shallot-2009/Ketupa-EDA-Lite-1.5B/releases/tag/v2026.12.16)，在 **Assets** 下载四个 `*-of-00004.gguf` 和 `GGUF-SHA256SUMS`。四片必须保留原文件名并放在同一目录。
2. 从 [llama.cpp Releases](https://github.com/ggml-org/llama.cpp/releases) 选择与你的 Windows 或 Linux、CPU 架构和 GPU 匹配的预编译包。解压到本地；不要从未经验证的镜像下载可执行文件。精简的 Debian/Ubuntu 若提示找不到 `libgomp.so.1`，请通过系统包管理器安装 `libgomp1` 后再启动。
3. 在模型目录校验文件。Linux 用 `sha256sum -c GGUF-SHA256SUMS`。Windows 在 PowerShell 运行：

   ```powershell
   Get-Content .\GGUF-SHA256SUMS | ForEach-Object {
       $expected, $name = $_ -split '  ', 2
       if ((Get-FileHash -Algorithm SHA256 -LiteralPath $name).Hash -ne $expected) {
           throw "校验失败：$name"
       }
   }
   ```

如果 GitHub 暂时未列齐四个附件，可用[官方单文件 GGUF](https://asen-tech.com/v1/product/model)，后面的命令把 `-m` 参数改为该单文件路径。

## 2. 命令行独立使用

从能调用 llama.cpp 的目录运行以下命令；若模型放在别处，将 `-m` 后的路径替换为第一片的完整路径。Windows 在执行文件目录用 `./llama-cli.exe`，Linux 未加入 PATH 时用 `./llama-cli`。

```sh
llama-cli -m Ketupa-EDA-Lite-1.5B-F16-00001-of-00004.gguf -cnv -c 4096 -n 512
```

没有合适 GPU 时加 `-ngl 0`；有兼容的 GPU 运行包且显存足够时，可尝试 `-ngl 99`。遇到内存不足，先缩短上下文（例如 `-c 2048`），再降低 GPU 卸载层数。不同硬件速度会不同。

## 3. 作为其他智能体的参谋

启动本地服务，默认只监听回环，**不暴露给局域网或公网**：

```sh
llama-server -m Ketupa-EDA-Lite-1.5B-F16-00001-of-00004.gguf --alias Ketupa-EDA-Lite-1.5b --host 127.0.0.1 --port 8080 -c 4096
```

先访问 `http://127.0.0.1:8080/v1/models`，确认模型 ID 是 `Ketupa-EDA-Lite-1.5b`。支持 OpenAI Chat Completions 的调用侧可直接使用该 ID 和 Base URL `http://127.0.0.1:8080/v1`。对于不直接支持这个接口的主智能体，保留它原来的主模型，让它按需运行仓库的 [`examples/chat.py`](examples/chat.py) 取回建议：

```sh
python examples/chat.py "Ketupa 1.0.3 项目中，建草稿前要确认哪些版图、叠层和端口定义？请按已知和待确认分组。"
```

推荐在问题里写清 Ketupa 版本、目标和已知参数，只让参谋输出计划、草稿或待核对项。不要把推理输出当成真实运行回执或测量报告。

如果不想本地启动，可用公开 Base URL `https://asen-tech.com/v1`：在示例里加 `--base-url https://asen-tech.com/v1`。线上请求不要携带未获准外发的工程资料；保密场景用本机接口。
