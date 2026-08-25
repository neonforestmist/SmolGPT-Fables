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

## 6. Prompt and output from the hosted model

### Input

```text
Story idea: Two rival mapmakers must share one observatory during the season when stars change their names.
Genre: Romance
Scenes: 3

Name: Mara
About them: A careful mapmaker who wants credit for her work.

Name: Ilyan
About them: A wandering artist looking for a home.

Setting: A cliffside observatory above a winter port.
Important moments: The star charts begin changing; Mara and Ilyan discover a shared error; they publish the corrected map together.
Details: Include a brass compass and snow on the observatory glass. Avoid a tragic ending.
Ending: Hopeful, with their work and trust made public.
```

### Actual SmolGPT-Fables v1 output

```markdown
# The Names of Stars

### Scene 01:
A cliffside observatory above a winter port held the brass compass, its needle twitching as if sensing the shifting constellations. Mara adjusted her map, her fingers brushing the parchment with precision. Ilyan, his easel tucked under an arm, watched the sky darkening below. The stars had changed their names - Mara's charts now matched Ilyan's sketches.

### Scene 02:
They discovered a shared error in the data, their hands touching as they realized the same mistake had been made by both. Mara hesitated, her breath catching in her throat. Ilyan met her gaze, his eyes warm and steady. Together, they plotted the corrections on the paper, the star charts aligning once more.

### Scene 03:
The corrected map was published alongside Mara's name, its beauty and accuracy a testament to their partnership. Ilyan smiled, his brush poised over a new canvas, ready to start anew. They had found trust in each other, and their work would be remembered as one, not two.
```

This is a real three-scene generation from the hosted Studio at the published
SmolGPT-Fables v1 revision. It is included as an example of observed output,
not a promise that every prompt will use the same words.

Six complete generations are shown in the Studio's **Examples** tab, each in a
different genre and split between three- and six-scene stories.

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

## 9. License

Apache-2.0. Review the SmolLM2 model card and the dataset terms alongside this
card when assessing use and redistribution.
