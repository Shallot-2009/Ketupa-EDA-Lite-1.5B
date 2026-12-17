# Ketupa-EDA-Lite-1.5B

[中文](README.md) · [Model card](MODEL_CARD.md) · [Releases](https://github.com/Shallot-2009/Ketupa-EDA-Lite-1.5B/releases)

An open-weight EDA assistant customized by hongbo.li. The published v6 weights are a fine-tuned and merged derivative of [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct), not Qwen4. Use it as a standalone chat model or as a read-only advisor for Ketupa workflows, CIR netlists, layout methods, and signal/power integrity. It does not run solvers or certify engineering results.

## Models and quickstart

Download the [3.09 GB F16 GGUF](https://asen-tech.com/v1/product/model) or visit the [versioned GitHub release](https://github.com/Shallot-2009/Ketupa-EDA-Lite-1.5B/releases/tag/v2026.12.16). The original file's SHA-256 is `3cfabaed36f649c4f39ce247a7e52dde33ac9ac085f60234359ec7f2f25f8dfa`. For GitHub GGUF shards, if available, download all shards and pass the first file to `-m`.

```sh
llama-cli -m Ketupa-EDA-Lite-1.5B-F16.gguf -cnv -c 4096 -n 512
llama-server -m Ketupa-EDA-Lite-1.5B-F16.gguf --alias Ketupa-EDA-Lite-1.5b --host 127.0.0.1 --port 8080 -c 4096
```

The server is optional; run it separately when connecting another agent. Use `http://127.0.0.1:8080/v1` and model ID `Ketupa-EDA-Lite-1.5b`. Keep the primary agent in control; use this model for scoped advice and verify tool versions, flags, and outputs before acting. A no-key hosted API is available at `https://asen-tech.com/v1`; only send information approved for external processing.

## Evaluation and license

On 18 internal regression questions, without retrieval, both v5 and v6 passed 3/18. With the same retrieval and prompts, v5 passed 7/18 and v6 passed 10/18. The 17/18 result used additional runtime rules not included in the open weights. No independent signoff or superiority over general-purpose assistants is claimed.

The published weights and examples are under [Apache-2.0](LICENSE); see [NOTICE](NOTICE). Private training data, retrieval indexes, the production service, Ketupa Runtime, and third-party solvers are outside this release. Cite this release and the [Qwen2.5 Technical Report](https://arxiv.org/abs/2412.15115). The page structure follows [Qwen4](https://github.com/QwenLM/Qwen4) as a publication reference only.
