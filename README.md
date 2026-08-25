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

These three representative cards show complete, captured outputs from
SmolGPT-Fables v1 generations in the Studio's **Examples** tab. They are
stacked for easy reading: two three-scene stories and one six-scene story. The
hosted Studio contains six complete examples in total.

<details open>
<summary><strong>The Names of Stars</strong> · Romance · 3 scenes · Mara Vale, Ilyan Rook</summary>

```markdown
### Scene 01:
The cliffside observatory above the winter port held a brass compass, its needle trembling in the cold air. Mara Vale, a rival mapmaker, stood beside the window, her eyes fixed on the stars streaming across the sky. Ilyan Rook, her counterpart, stood at the edge of the room, his gaze fixed on the map spread out before him. The air was thick with tension, as the two mapmakers knew that the season when stars changed their names would soon arrive, and with it, the chance to claim the greatest prize in the world of cartography.

### Scene 02:
As the night wore on, Mara and Ilyan found themselves drawn to the same corner of the room, where a single, unmarked map lay spread out before them. The map was old, its ink faded to a deep brown, but it was clear that it had been drawn by a master hand. Mara and Ilyan both knew that the map was the key to unlocking the greatest prize in the world of cartography, and they both knew that they had to have it.

### Scene 03:
As the night wore on, Mara and Ilyan found themselves engaged in a heated debate over the map. Mara argued that the map was too old to be of any use, while Ilyan argued that the map was too valuable to be shared. The debate raged on, with neither side willing to back down. But just as it seemed that the debate would never end, a sudden movement caught everyone's eye.
```
</details>

<details open>
<summary><strong>The Last Crossing</strong> · Folklore · 3 scenes · Orra and the fox</summary>

```markdown
# The Last Crossing

### Scene 01:
The braided river where crossings are paid for with useful stories swirled in mist as Orra stepped aboard her ferry. Frost creaked beneath the lantern, and she counted the last passenger before river freeze - a fox carrying a village's missing shadow. Its fur shimmered like moonlight, and its eyes gleamed with ancient wisdom.

### Scene 02:
Orra learned the shadow belonged to the village. It had been lost in the chaos of harvest, when laughter and tears mingled in the wind. The fox sat beside her, its paws brushing the edge of the bell that hummed softly, echoing the village's heartbeat. She realized the crossing was not just a journey but a gift.

### Scene 03:
As the river froze, Orra set the fox ashore, the shadow unfolding from its mouth like a wing. The fox vanished into the ice, leaving behind the bell and the memory of the village's joy. Orra watched as the river reshaped itself around them, and the story returned home.
```
</details>

<details open>
<summary><strong>The Teapot at Number Nine</strong> · Cozy fantasy · 6 scenes · Mina Bell, Pip</summary>

```markdown
### Scene 01:
The tiny row house where the teapot remembered every neighbor's favorite song held its breath as Mina Bell entered. She had returned the borrowed teapot, but the house's annual porch supper was already in full swing. The teapot, its china glinting in the soft light, seemed to be watching Mina with a quiet curiosity.

### Scene 02:
As Mina approached the porch, the teapot began to sing. Its voice was low and melodious, filling the air with the scent of old china and fresh tea. The neighbors, who had been chatting and laughing, paused in their conversation, their faces filled with wonder.

### Scene 03:
Mina stood frozen, her eyes fixed on the teapot as it sang. She had never seen anything like it before. The teapot, sensing her wonder, continued to sing, its voice growing louder and more vibrant with each passing moment.

### Scene 04:
As the teapot sang, the porch supper began to take shape. The neighbors, who had been watching Mina with curiosity, began to gather around the teapot, their faces filled with wonder. The teapot, sensing their excitement, continued to sing, its voice growing louder and more vibrant with each passing moment.

### Scene 05:
As the teapot sang, the neighbors began to share stories and laughter. The teapot, sensing their joy, continued to sing, its voice growing louder and more vibrant with each passing moment. Mina, who had been watching the scene unfold, felt a sense of wonder and connection that she had never felt before.

### Scene 06:
As the teapot sang, the neighbors began to disperse, each carrying a small piece of the teapot's magic. Mina, who had been watching the scene unfold, felt a sense of wonder and connection that she had never felt before. She knew that she would carry the teapot's magic with her always, and that she would never forget the sense of wonder and connection that it had brought into her life.
```
</details>

These are observed generations from the published v1 revision, not promises that
every prompt will use the same words.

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
