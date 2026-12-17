# Ketupa-EDA-Lite-1.5B

[English](README.en.md) · [模型卡](MODEL_CARD.md) · [GitHub Releases](https://github.com/Shallot-2009/Ketupa-EDA-Lite-1.5B/releases) · [Apache-2.0](LICENSE)

## 简介

Ketupa-EDA-Lite-1.5B 是 hongbo.li 创建并定制的轻量级 EDA 模型。它基于 [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) 定向微调并合并权重，面向 Ketupa 工作流、CIR 网表、自动布局方法和 SI/PI 分析。它可以独立对话，也可作为主智能体的只读参谋。它不是求解器，不会自行启动 CAD 工具或执行仿真。

## 发布动态与模型

当前公开权重来自 `2026.12.16` 的 v6 发行，约 15.44 亿参数。免模型 Key、设备绑定和联网心跳。

| 模型 ID | 格式 | 下载 |
| --- | --- | --- |
| `Ketupa-EDA-Lite-1.5b` | F16 GGUF，单文件 3.09 GB | [官方单文件](https://asen-tech.com/v1/product/model) · [GitHub 发行](https://github.com/Shallot-2009/Ketupa-EDA-Lite-1.5B/releases/tag/v2026.12.16) |

原始单文件的 SHA-256：`3cfabaed36f649c4f39ce247a7e52dde33ac9ac085f60234359ec7f2f25f8dfa`。可用 Windows `Get-FileHash <文件名> -Algorithm SHA256` 或 Linux `sha256sum <文件名>` 核对。GitHub 分片如有提供，下载全部分片放在同一目录，把第一片传给 `-m`；分片的散列以发行附件中的 `SHA256SUMS` 为准。

## 快速开始

### 独立对话（Windows / Linux）

安装与平台匹配的官方 [llama.cpp](https://github.com/ggml-org/llama.cpp/releases)，把下载的单文件命名为 `Ketupa-EDA-Lite-1.5B-F16.gguf`。Windows 若未把程序加入 PATH，使用 `./llama-cli.exe` 和 `./llama-server.exe`。

```sh
llama-cli -m Ketupa-EDA-Lite-1.5B-F16.gguf -cnv -c 4096 -n 512
```

可以先问：「Ketupa 1.0.3 中如何整理一套 SI 仿真工程？请区分准备、校验与实际求解。」

### 作为参谋

让本地服务提供 OpenAI 兼容的 Chat Completions 接口：

```sh
llama-server -m Ketupa-EDA-Lite-1.5B-F16.gguf --alias Ketupa-EDA-Lite-1.5b --host 127.0.0.1 --port 8080 -c 4096
```

把 `http://127.0.0.1:8080/v1` 和模型 ID `Ketupa-EDA-Lite-1.5b` 配给调用侧。保留 Codex、Claude Code 或其他主智能体原有主模型，由它把**只读审阅、参数确认或 CIR 草稿**等子任务交给 Ketupa，再独立验证参谋建议。以下示例仅需 Python 3：

```sh
python examples/chat.py "审阅一份 CIR 草稿前，应先核对哪些 Ketupa 版本和参数？"
```

也可显式指定 [公网 API](https://asen-tech.com/v1/models) 的 Base URL `https://asen-tech.com/v1`。公网仅发送获准外发的内容，私有版图、工程和数据优先本地处理。如果只部署本仓库的权重，不需要 Ketupa 仿真内核；实际仿真仍需单独安装并授权对应的软件。

## 评测与边界

内部 18 题回归中，同一索引与提示下，v5 为 7/18、v6 为 10/18；两者仅权重都是 3/18。加上定向运行时规则后为 17/18，**该数字不是本公开权重单独的正确率**。未做独立新工程盲测、主模型对照或工程签核验证。模型可能混淆版本、参数和结果；工程上请使用对应版本的文档和实机验证。详细见 [模型卡](MODEL_CARD.md)。

## 许可证与引用

此仓库公开的衍生权重与示例代码使用 [Apache License 2.0](LICENSE)，请保留 [NOTICE](NOTICE) 和上游署名。公开的是权重、模型卡和调用示例，不含私有训练语料、检索库、生产服务源码、Ketupa Runtime 或第三方求解器。发布页结构参考 [Qwen4](https://github.com/QwenLM/Qwen4)，但本模型**不是** Qwen4 衍生版。

引用：hongbo.li，*Ketupa-EDA-Lite-1.5B*，v2026.12.16。使用底座研究成果时请同时引用 [Qwen2.5 Technical Report](https://arxiv.org/abs/2412.15115)。问题可提交至 [GitHub Issues](https://github.com/Shallot-2009/Ketupa-EDA-Lite-1.5B/issues)，请勿附原始客户工程、令牌或许可证。
