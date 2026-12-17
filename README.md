# Ketupa-EDA-Lite-1.5B

[English](README.en.md) · [GitHub 下载](https://github.com/Shallot-2009/Ketupa-EDA-Lite-1.5B/releases/tag/v2026.12.16) · [部署手册](DEPLOYMENT.md) · [模型卡](MODEL_CARD.md)

Ketupa-EDA-Lite-1.5B 是由 **hongbo.li** 定制的 EDA 助手，基于 [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) 微调。可以在自己的电脑上独立对话，也可以作为其他智能体的只读参谋。

## 能做什么

- **CIR 网表与工作流**：起草网表、梳理工程结构和参数，提示需要按当前 Ketupa 版本核对的地方。
- **SI/PI 和布局**：解释差分阻抗、S 参数、TDR 等概念，给出版图检查思路和仿真准备清单。
- **协助主智能体**：接收版本、目标和已知参数，返回建议、假设与待核实项。实际执行与结果校验仍由调用侧负责。

## 下载模型

在 [GitHub Releases](https://github.com/Shallot-2009/Ketupa-EDA-Lite-1.5B/releases/tag/v2026.12.16) 下载四个 `Ketupa-EDA-Lite-1.5B-F16-0000*-of-00004.gguf`，放在同一目录。它们合计约 **3.09 GB**，是同一份完整 F16 权重；不用解压或手动合并。校验值见同页的 `GGUF-SHA256SUMS`。如果 GitHub 附件未显示齐全，也可下载[官方单文件](https://asen-tech.com/v1/product/model)，把 `-m` 改为单文件路径。

如果装有 GitHub CLI，可以一次下载：

```sh
gh release download v2026.12.16 --repo Shallot-2009/Ketupa-EDA-Lite-1.5B --pattern "*-of-00004.gguf" --pattern "GGUF-SHA256SUMS"
```

## 快速部署

先获取适合平台的 [llama.cpp](https://github.com/ggml-org/llama.cpp/releases)。Windows 未配置 PATH 时，用 `./llama-cli.exe` 或 `./llama-server.exe`。

**独立对话**：把第一片作为模型参数，llama.cpp 会自动加载同目录的其余三片。

```sh
llama-cli -m Ketupa-EDA-Lite-1.5B-F16-00001-of-00004.gguf -cnv -c 4096 -n 512
```

**接入参谋**：在本机启动 OpenAI 兼容接口。

```sh
llama-server -m Ketupa-EDA-Lite-1.5B-F16-00001-of-00004.gguf --alias Ketupa-EDA-Lite-1.5b --host 127.0.0.1 --port 8080 -c 4096
```

在调用侧使用 Base URL `http://127.0.0.1:8080/v1` 和模型 ID `Ketupa-EDA-Lite-1.5b`。也可用仓库里的 Python 示例调用：

```sh
python examples/chat.py "请列出草拟一个 LPDDR CIR 网表前必须确认的输入，不调用求解器。"
```

Windows/Linux 的具体步骤、下载校验、GPU 选项、参谋用法和公网接口见 [部署手册](DEPLOYMENT.md)。无需模型 Key；实际运行 Ketupa 仿真或第三方求解器需另行安装和授权。

## 许可与边界

公开权重和示例使用 [Apache-2.0](LICENSE)，保留 [NOTICE](NOTICE) 与上游署名。模型输出是建议和草稿，不是已执行的仿真或工程签核。此仓库不包含私有训练语料、检索库、生产服务配置或 Ketupa Runtime。引用时可注明本模型版本及 [Qwen2.5 Technical Report](https://arxiv.org/abs/2412.15115)。
