# Model card: Ketupa-EDA-Lite-1.5B

| Field | Value |
| --- | --- |
| Product creator/customizer | hongbo.li |
| Base model | [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) |
| Release | `v2026.12.16`, merged v6 weights |
| Parameter count | 1,543,714,304 |
| Public artifact | F16 GGUF, 3,093,671,680 bytes as one file |
| Recommended inputs | Chinese or English EDA text; non-sensitive examples |
| License | Apache-2.0, with base-model attribution |

## Adaptation and intended use

The v6 adaptation used supervised low-rank fine-tuning: 441 curated EDA examples over three epochs and 333 logged optimizer updates. The adapter was merged before conversion to GGUF. This is not a from-scratch base model or a simulation-feedback RL run. The intended use is text assistance for workflow planning, CIR drafts, SI/PI and layout analysis, and parameter review. This release does not include private datasets or an exact training reproduction bundle.

## Evaluation

The figures below are from a small internal regression set, not a new engineering project or independent benchmark. Raw weights and the packaged advisor are different evaluation targets.

| Configuration | v5 | v6 |
| --- | ---: | ---: |
| No retrieval | 3/18 | 3/18 |
| Same retrieval index and prompts | 7/18 | 10/18 |
| Retrieval plus targeted runtime rules | — | 17/18 |

The final row includes ten direct rule responses and must not be attributed to the weights. Real generation was exercised on Windows x64 and native Linux x64; these smoke tests do not validate an EDA design or universal hardware support.

## Limitations and review

- The model can hallucinate syntax, release-specific flags, material properties, topology, and numerical results. Treat suggested files as drafts. Cross-check against the actual Ketupa runtime, versioned help and real solver output.
- Example observed during a hosted smoke test: the answer incorrectly related differential impedance to wavelength. For a symmetric pair in odd-mode excitation, `Zdiff = 2 × Zodd`; numerical impedance must come from the actual interconnect geometry and extraction. API availability is not evidence of answer correctness.
- The GGUF has no bundled retrieval index, proprietary netlist library, simulation runtime, action executor or secret configuration. Local and hosted answers may differ if their prompts or retrieval differ.
- Do not submit confidential material to a hosted endpoint without permission. Open weights do not guarantee that arbitrary outputs are accurate, non-infringing or free of memorization. Verify outputs before use.
- Ketupa Runtime and commercial solvers are separate products; the release grants no licenses to run them.
