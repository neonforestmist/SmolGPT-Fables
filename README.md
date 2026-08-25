# SmolGPT-Fables v1

<p align="center">
  <a href="https://github.com/neonforestmist/SmolGPT-Fables-iOS"><img src="https://raw.githubusercontent.com/neonforestmist/SmolGPT-Fables-iOS/main/docs/smolgpt-fables-banner.png" alt="SmolGPT-Fables watercolor banner with butterflies" width="100%"></a>
</p>

<p align="center">
  <a href="https://huggingface.co/neonforestmist/smolgpt-fables"><img src="https://img.shields.io/badge/Hugging%20Face-Model-FFD21E?logo=huggingface&logoColor=black" alt="Hugging Face model"></a>
  <a href="https://huggingface.co/spaces/neonforestmist/SmolGPT-Fable-Studio"><img src="https://img.shields.io/badge/Live-ZeroGPU%20Demo-22c55e?logo=huggingface&logoColor=white" alt="Live ZeroGPU demo"></a>
  <a href="https://huggingface.co/neonforestmist/smolgpt-fables-coreml"><img src="https://img.shields.io/badge/iPhone-Core%20ML-111827?logo=apple&logoColor=white" alt="iPhone Core ML companion"></a>
  <a href="https://huggingface.co/datasets/neonforestmist/smolgpt-markdown-stories"><img src="https://img.shields.io/badge/Dataset-Training%20Stories-6b7280?logo=huggingface&logoColor=white" alt="Training stories dataset"></a>
  <a href="https://github.com/neonforestmist/SmolGPT-Fables#core-ml-validation"><img src="https://img.shields.io/badge/Quality%20checks-passing-22c55e" alt="Quality checks passing"></a>
  <a href="https://github.com/neonforestmist/SmolGPT-Fables/blob/main/LICENSE"><img src="https://img.shields.io/badge/Code-Apache%202.0-dc2626?logo=apache&logoColor=white" alt="Apache 2.0 license"></a>
</p>

## 1. Overview

SmolGPT-Fables turns a simple story idea into a short, structured fable. It is
designed for readable one-to-six-scene stories with named characters, clear
settings, and an ending target.

This repository is the public GitHub home for the SmolGPT-Fables v1 model card,
story-focused evaluations, and reproducible benchmark scripts. The canonical
Hugging Face card is [neonforestmist/smolgpt-fables](https://huggingface.co/neonforestmist/smolgpt-fables).
Try the hosted [SmolGPT-Fable-Studio](https://huggingface.co/spaces/neonforestmist/SmolGPT-Fable-Studio),
or use the [SmolGPT-Fables-iOS](https://github.com/neonforestmist/SmolGPT-Fables-iOS)
app for private, on-device writing.

## 2. Model variants

| Variant | Size | Format | Best for |
|---|---:|---|---|
| SmolGPT-Fables v1 | 3.42 GB | BF16 `safetensors` | Transformers and full model precision |
| SmolGPT-Fables v1 Compact | 1.06 GB | `Q4_K_M` GGUF | llama.cpp-compatible runtimes |
| SmolGPT-Fables v1 Apple | 0.96 GB | Core ML INT4 | Native Apple apps |

The standard and GGUF files are published in the [main model repository](https://huggingface.co/neonforestmist/smolgpt-fables).
The Apple package and tokenizer assets are published separately in the [Core ML repository](https://huggingface.co/neonforestmist/smolgpt-fables-coreml).
All three variants represent the same 1.71B-parameter SmolGPT-Fables v1 model.

## 3. Story behavior evaluation

This is a focused 60-prompt development evaluation of the behavior used by the
Fable Studio. It is not a claim of broad language-model benchmark performance.

| Check | Result |
|---|---:|
| Stories containing every requested full name | **60 / 60 (100%)** |
| First name combined with the wrong surname | **0 / 60** |
| Studio behavior gates | **All passed** |
| Strict writing suite | **32 / 60 (53.3%)** |
| Minimum distinct-trigram rate | **0.8394** (target 0.8500) |

The strict suite most often found incomplete causal resolution and scene-length
misses. These results are useful signals for this product's story workflow, not
guarantees for every prompt.

## 4. Story-focused comparison

This is the comparison that matters for the Fables Studio. All three models
received the same ten story briefs: a mix of three- and six-scene requests,
different genres, named characters, settings, and required story details.
Decoding was deterministic. Bold marks the best direction in each row.

| Story check (10 shared briefs) | SmolGPT-Fables v1 | SmolLM2 1.7B Instruct | Qwen2.5 1.5B Instruct |
|---|---:|---:|---:|
| Requested names retained | 6 / 10 (60%) | 8 / 10 (80%) | **9 / 10 (90%)** |
| Story detail anchors retained | 12 / 20 (60%) | **14 / 20 (70%)** | **14 / 20 (70%)** |
| Exact requested scene count | **9 / 10 (90%)** | 5 / 10 (50%) | 0 / 10 (0%) |
| Story contract pass (names + scene count) | **5 / 10 (50%)** | 4 / 10 (40%) | 0 / 10 (0%) |

The complete prompt suite, pinned revisions, raw SmolGPT-Fables example
captures, and per-prompt results are in the
[`benchmarks/smolgpt_fables_story_comparison_v1.json`](benchmarks/smolgpt_fables_story_comparison_v1.json)
report. This is a focused product measurement, not a broad language-model
leaderboard.

## 5. Core ML validation

The separate Apple package passed the published conversion and numerical smoke
checks in its [`coreml_manifest.json`](https://huggingface.co/neonforestmist/smolgpt-fables-coreml/blob/main/coreml/coreml_manifest.json):

| Check | Result |
|---|---:|
| Core ML conversion | Passed |
| INT4 compression | Passed |
| Stateful prediction smoke test | Passed |
| FP16 / INT4 cosine similarity | **0.9529** |
| Matching top token | **Yes** |
| Top-5 token overlap | **4 / 5** |

The [reference iOS implementation](https://github.com/neonforestmist/SmolGPT-Fables-iOS)
downloads the Core ML package once, verifies checksums, compiles it on-device,
and generates locally.

## 6. Examples from the hosted Studio

These six compact cards use real opening excerpts from SmolGPT-Fables v1
generations in the Studio's **Examples** tab. The full stories remain available
there without making this card unnecessarily long.

<table>
  <tr>
    <td width="33%" valign="top"><strong>The Names of Stars</strong><br><em>Romance · 3 scenes</em><br><small>Mara Vale · Ilyan Rook<br>“The cliffside observatory above the winter port held a brass compass...”</small></td>
    <td width="33%" valign="top"><strong>The Rain Archive</strong><br><em>Solarpunk · 3 scenes</em><br><small>Sef Arin · Nadi Pell<br>“The copper gutter of the cooperative city gleamed in the morning light...”</small></td>
    <td width="33%" valign="top"><strong>The Last Crossing</strong><br><em>Folklore · 3 scenes</em><br><small>Orra · the fox<br>“The braided river where crossings are paid for with useful stories swirled in mist...”</small></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><strong>The Blue Lantern Ledger</strong><br><em>Detective noir · 6 scenes</em><br><small>Nell Mercer · Jonas Pike<br>“The rain-glossed harbor district where every streetlamp burned blue held a secret...”</small></td>
    <td width="33%" valign="top"><strong>The Crown of Small Things</strong><br><em>High fantasy · 6 scenes</em><br><small>Elian Thorn · Queen Sera<br>“The mountain kingdom’s bridges were woven from living silver...”</small></td>
    <td width="33%" valign="top"><strong>The Teapot at Number Nine</strong><br><em>Cozy fantasy · 6 scenes</em><br><small>Mina Bell · Pip<br>“The tiny row house where the teapot remembered every neighbor’s favorite song...”</small></td>
  </tr>
</table>

Each excerpt is taken from the first scene of a complete generation; the
examples are presented as observed output, not a promise that every prompt will
use the same words.

## 7. Training and provenance

SmolGPT-Fables v1 was adapted from
[HuggingFaceTB/SmolLM2-1.7B-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct)
using the [smolgpt-markdown-stories dataset](https://huggingface.co/datasets/neonforestmist/smolgpt-markdown-stories).

## 8. Limitations

- Names and requested scene counts are learned behavior, not hard guarantees.
- Longer stories can lose continuity or end weakly.
- The model may repeat phrases or flatten cultural nuance.
- It is English-focused and intended for creative writing, not factual advice.
- Review and edit generated writing before sharing it.

## 9. Citation

If SmolGPT-Fables v1 is useful in your work, please cite the model release:

```bibtex
@misc{lozada2026smolgptfables,
  author = {Lukas Lozada Perez},
  title = {SmolGPT-Fables v1},
  year = {2026},
  howpublished = {Hugging Face model card},
  url = {https://huggingface.co/neonforestmist/smolgpt-fables}
}
```

For work that uses the underlying model or training data, also cite
[SmolLM2](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) and the
[smolgpt-markdown-stories dataset](https://huggingface.co/datasets/neonforestmist/smolgpt-markdown-stories).

## 10. License

Apache-2.0. Review the SmolLM2 model card and the dataset terms alongside this
card when assessing use and redistribution.
