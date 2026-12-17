# Model card: Ketupa-EDA-Lite-1.5B

| Field | Value |
| --- | --- |
| Product creator/customizer | hongbo.li |
| Base model | [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) |
| Release | `v2026.12.16`, merged v6 weights |
| Parameter count | 1,543,714,304 |
| Distribution | F16 GGUF; four native shards or the official single file |
| Input | Chinese or English EDA text |
| License | [Apache-2.0](LICENSE), with [upstream attribution](NOTICE) |

## Intended use

The base model was adapted with supervised fine-tuning for EDA, then merged and converted to GGUF. Use it for CIR drafts, workflow preparation, version and parameter review, and layout or SI/PI questions. It can answer by itself or advise a primary agent through a chat API. See [deployment](DEPLOYMENT.md).

## Scope and limitations

- This is a text model, not a CAD tool, solver, or signoff authority. Check circuit syntax and options against the specific runtime version, and verify numerical claims against actual results.
- The weights do not bundle private retrieval data, netlist libraries, connectors, or engineering execution. A separately configured hosted service may answer differently from the local weights.
- Prefer local inference for confidential projects. The public release does not include the training corpus, production services, Ketupa Runtime, or any commercial solver license.
