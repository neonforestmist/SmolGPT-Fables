# SmolGPT-Fables v1

<p align="center">
  <a href="https://huggingface.co/neonforestmist/smolgpt-fables"><img src="assets/banner.png" alt="SmolGPT-Fables watercolor banner with butterflies" width="100%"></a>
</p>

<p align="center">
<a href="https://huggingface.co/neonforestmist/smolgpt-fables/tree/main"><img src="./assets/model-files.svg" width="162" height="44" alt="Model files"></a>
<a href="https://huggingface.co/spaces/neonforestmist/SmolGPT-Fable-Studio"><img src="./assets/open-studio.svg" width="162" height="44" alt="Open Studio"></a>
<a href="https://github.com/neonforestmist/SmolGPT-Fables"><img src="./assets/source-code.svg" width="162" height="44" alt="Source code"></a>
<a href="https://huggingface.co/datasets/neonforestmist/smolgpt-markdown-stories"><img src="./assets/training-stories.svg" width="162" height="44" alt="Training stories"></a><br>
<a href="https://github.com/neonforestmist/SmolGPT-Fables-iOS"><img src="./assets/ios-app.svg" width="162" height="44" alt="iOS app"></a>
<a href="https://huggingface.co/neonforestmist/smolgpt-fables/tree/main/coreml"><img src="./assets/core-ml-int4.svg" width="162" height="44" alt="Core ML INT4"></a>
<a href="https://github.com/neonforestmist/SmolGPT-Fables/actions/workflows/ci.yml"><img src="./assets/quality-checks.svg" width="162" height="44" alt="Quality checks"></a>
<a href="https://raw.githubusercontent.com/neonforestmist/SmolGPT-Fables/main/LICENSE"><img src="./assets/apache-2-0.svg" width="162" height="44" alt="Apache 2.0"></a>
</p>

<p align="center"><strong>A compact 1.71B-parameter model for writing structured one-to-six-scene fables.</strong></p>

## 1. Choose how to run it

| Experience | Best for | Start here |
|---|---|---|
| Hosted Studio | Trying the model without installing anything | [Open SmolGPT-Fable-Studio](https://huggingface.co/spaces/neonforestmist/SmolGPT-Fable-Studio) |
| Local Transformers | Running the full model from this repository | [`python generate.py --prompt "..."`](#2-quick-start) |
| GGUF | llama.cpp-compatible desktop runtimes | [Download `Q4_K_M`](https://huggingface.co/neonforestmist/smolgpt-fables/blob/main/SmolGPT-Fables-v1-Q4_K_M.gguf) |
| iPhone / Apple | Private Core ML generation | [Open SmolGPT-Fables-iOS](https://github.com/neonforestmist/SmolGPT-Fables-iOS) |

## 2. Quick start

```bash
git clone https://github.com/neonforestmist/SmolGPT-Fables.git
cd SmolGPT-Fables
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python generate.py --prompt "Write a three-scene folklore story about a ferryperson and a fox carrying a village's missing shadow."
```

The first local run downloads the pinned full-precision model from Hugging Face.
Use `python generate.py --help` to select CPU, CUDA, or Apple MPS and adjust the
generation length or sampling settings.

## 3. Model variants

| Variant | Size | Format | Best for |
|---|---:|---|---|
| SmolGPT-Fables v1 | 3.42 GB | BF16 `safetensors` | Transformers and full model precision |
| SmolGPT-Fables v1 Compact | 1.06 GB | `Q4_K_M` GGUF | llama.cpp-compatible runtimes |
| SmolGPT-Fables v1 Apple | 0.96 GB | Core ML INT4 | Native Apple apps |

Get all three formats from the [SmolGPT-Fables model files](https://huggingface.co/neonforestmist/smolgpt-fables/tree/main).
For the Apple build, download the complete Core ML package and tokenizer files without downloading the BF16 or GGUF weights:

```bash
hf download neonforestmist/smolgpt-fables --include 'coreml/*' '*.json' 'merges.txt' --local-dir SmolGPT-Fables-Apple
```

All three variants represent the same 1.71B-parameter SmolGPT-Fables v1 model.

## 4. Evaluation

### 4.1 Studio/product-pipeline evaluation

This 60-prompt development suite exercises the Studio-shaped workflow: its
structured story briefs, production prompt contract, generation settings, and
behavior gates. It measures the configured product pipeline rather than the raw
model in isolation, and it is not a broad language-model benchmark.

| Check | Result |
|---|---:|
| Stories containing every requested full name | **60 / 60 (100%)** |
| First name combined with the wrong surname | **0 / 60** |
| Studio behavior gates | **All passed** |
| Strict writing suite | **32 / 60 (53.3%)** |
| Minimum distinct-trigram rate | **0.8394** (target 0.8500) |

The strict suite most often found incomplete causal resolution and scene-length
misses. These results describe this specific Studio workflow, not guarantees for
every prompt or every inference setup.

### 4.2 Raw-model comparative evaluation

This separate comparison sends the same ten minimal story briefs directly to
SmolGPT-Fables, SmolLM2, and Qwen through one harness. It scores the raw decoded
text without the Studio's product-specific behavior gates. Decoding was
deterministic. Bold marks the best direction in each row.

| Story check (10 shared briefs) | SmolGPT-Fables v1 | SmolLM2 1.7B Instruct | Qwen2.5 1.5B Instruct |
|---|---:|---:|---:|
| Requested names retained | 6 / 10 (60%) | 8 / 10 (80%) | **9 / 10 (90%)** |
| Story detail anchors retained | 12 / 20 (60%) | **14 / 20 (70%)** | **14 / 20 (70%)** |
| Exact requested scene count | **9 / 10 (90%)** | 5 / 10 (50%) | 0 / 10 (0%) |
| Story contract pass (names + scene count) | **5 / 10 (50%)** | 4 / 10 (40%) | 0 / 10 (0%) |

#### Why the name-retention totals differ

The `60 / 60` result above and the `6 / 10` result here come from different
prompt suites, harnesses, and scoring conditions. The first evaluates the
configured Studio/product pipeline; the second isolates raw model generations
under a shared cross-model contract. The values answer different questions and
should not be compared as if they came from one test run.

The complete prompt suite, pinned revisions, raw SmolGPT-Fables example
captures, and per-prompt results are in the
[`benchmarks/smolgpt_fables_story_comparison_v1.json`](benchmarks/smolgpt_fables_story_comparison_v1.json)
report. This is a focused product measurement, not a broad language-model
leaderboard.

### 4.3 General-capability sanity check

SmolGPT-Fables is specialized for structured creative-writing behavior; it is
not intended to make SmolLM2 universally stronger at unrelated language-model
tasks. This compact zero-shot check documents that tradeoff directly. Bold
marks the highest measured score in each row.

| Task | SmolGPT-Fables v1 | SmolLM2 1.7B Instruct | Qwen2.5 1.5B Instruct |
|---|---:|---:|---:|
| IFEval (instruction-level strict accuracy) | 54.55% | **59.60%** | 53.54% |
| HellaSwag (normalized accuracy) | 62.50% | **67.19%** | 54.69% |
| ARC Easy (normalized accuracy) | **67.19%** | **67.19%** | 54.69% |
| PIQA (normalized accuracy) | 68.75% | 71.88% | **73.44%** |
| WinoGrande (accuracy) | 62.50% | **67.19%** | 65.62% |
| MMLU (accuracy) | 48.77% | 50.44% | **60.12%** |

All three pinned revisions were evaluated together with
`lm-evaluation-harness` 0.4.9, zero-shot chat templates, and a fixed 64-example
cap per task; MMLU applies that cap across its subject tasks. These are
directional sanity checks rather than full-test-set leaderboard results. The
exact revisions, raw scores, hardware, and metric selection are recorded in
[`benchmarks/smolgpt_fables_lm_eval_v1.json`](benchmarks/smolgpt_fables_lm_eval_v1.json),
and the reproducible runner is in
[`tools/benchmark_smolgpt_fables.py`](tools/benchmark_smolgpt_fables.py).

## 5. Core ML validation

The Apple package passed the published conversion and numerical smoke
checks in the [validation manifest](https://huggingface.co/neonforestmist/smolgpt-fables/blob/main/coreml/coreml_manifest.json):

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
