"""Measure story behavior on the same small prompt suite for three models.

This is intentionally a product-facing comparison: every model receives the
same short story brief, requested scene count, character names, and output
contract. It reports name retention, exact scene-count compliance, and a
combined story-contract pass rate. It is not a general language-model score.

Run locally with the Modal environment configured for this project:

    modal run tools/benchmark_story_focus.py
"""

from __future__ import annotations

import json
import re
import time
from datetime import UTC, datetime
from typing import Any

import modal


APP_NAME = "smolgpt-fables-story-focus"
GPU = "A10G"
MAX_SCENES = 6

MODELS = (
    {
        "key": "smolgpt_fables_v1",
        "repo": "neonforestmist/smolgpt-fables",
        "revision": "4245b8a4359e4490be58aaf8ac919dc371b6570e",
        "label": "SmolGPT-Fables v1",
    },
    {
        "key": "smollm2_1_7b_instruct",
        "repo": "HuggingFaceTB/SmolLM2-1.7B-Instruct",
        "revision": "31b70e2e869a7173562077fd711b654946d38674",
        "label": "SmolLM2 1.7B Instruct",
    },
    {
        "key": "qwen2_5_1_5b_instruct",
        "repo": "Qwen/Qwen2.5-1.5B-Instruct",
        "revision": "989aa7980e4cf806f80c7fef2b1adb7bc71aa306",
        "label": "Qwen2.5 1.5B Instruct",
    },
)

# The suite intentionally spans the genres used in the public Examples tab.
# The first seven prompts are also the source of the real Fables examples.
PROMPTS = (
    {
        "id": "romance-stars",
        "title": "The Names of Stars",
        "genre": "Romance",
        "scene_count": 3,
        "names": ["Mara Vale", "Ilyan Rook"],
        "setting": "a cliffside observatory above a winter port",
        "idea": "Two rival mapmakers must share one observatory during the season when stars change their names.",
        "details": ["brass compass", "corrected map"],
    },
    {
        "id": "solarpunk-archive",
        "title": "The Rain Archive",
        "genre": "Solarpunk",
        "scene_count": 3,
        "names": ["Sef Arin", "Nadi Pell"],
        "setting": "a cooperative city built through red sandstone and shade gardens",
        "idea": "A seed librarian finds fresh rainwater inside a sealed desert archive and follows it to a forgotten climate promise.",
        "details": ["copper gutter", "hidden cistern"],
    },
    {
        "id": "folklore-crossing",
        "title": "The Last Crossing",
        "genre": "Folklore",
        "scene_count": 3,
        "names": ["Orra Fen", "the fox"],
        "setting": "a braided river where crossings are paid for with useful stories",
        "idea": "A ferryperson discovers that the final passenger before river freeze is a fox carrying a village's missing shadow.",
        "details": ["ferry bell", "village shadow"],
    },
    {
        "id": "noir-lantern",
        "title": "The Blue Lantern Ledger",
        "genre": "Detective Noir",
        "scene_count": 6,
        "names": ["Nell Mercer", "Jonas Pike"],
        "setting": "a rain-glossed harbor district where every streetlamp burns blue",
        "idea": "A private detective follows a missing ledger through dockside clubs before the midnight tide erases the evidence.",
        "details": ["blue lantern", "missing ledger"],
    },
    {
        "id": "fantasy-crown",
        "title": "The Crown of Small Things",
        "genre": "High Fantasy",
        "scene_count": 6,
        "names": ["Elian Thorn", "Queen Sera"],
        "setting": "a mountain kingdom whose bridges are woven from living silver",
        "idea": "A young archivist and a reluctant queen must return a stolen crown before the kingdom's bridges forget how to hold weight.",
        "details": ["living silver bridge", "stolen crown"],
    },
    {
        "id": "cozy-tea",
        "title": "The Teapot at Number Nine",
        "genre": "Cozy Fantasy",
        "scene_count": 6,
        "names": ["Mina Bell", "Pip"],
        "setting": "a tiny row house where the teapot remembers every neighbor's favorite song",
        "idea": "A new tenant tries to return a borrowed teapot before the house's annual porch supper begins.",
        "details": ["singing teapot", "porch supper"],
    },
    {
        "id": "cyberpunk-signal",
        "title": "Signal in the Rain",
        "genre": "Cyberpunk",
        "scene_count": 3,
        "names": ["Juno Kade", "Mek"],
        "setting": "a neon market beneath an elevated maglev line",
        "idea": "A street translator intercepts a message from a vanished city and must decide whether to broadcast it.",
        "details": ["broken translator", "neon market"],
    },
    {
        "id": "gothic-orchard",
        "title": "Tuesday in the Orchard",
        "genre": "Gothic Horror",
        "scene_count": 6,
        "names": ["Ari Wren", "the house"],
        "setting": "a rain-dark estate beside a shrinking orchard",
        "idea": "An estranged grandchild discovers that one dining room remains Tuesday evening while the rest of the house moves through the week.",
        "details": ["stopped clock", "shrinking orchard"],
    },
    {
        "id": "maritime-tide",
        "title": "The Tide That Waited",
        "genre": "Maritime Fiction",
        "scene_count": 3,
        "names": ["Rhea Moss", "Captain Odo"],
        "setting": "a lighthouse island where the tide pauses once each century",
        "idea": "A lighthouse keeper has one paused tide to repair the signal before ships mistake the island for open sea.",
        "details": ["salt lantern", "paused tide"],
    },
    {
        "id": "coming-of-age-kite",
        "title": "The Kite on the Roof",
        "genre": "Coming of Age",
        "scene_count": 3,
        "names": ["Tavi Chen", "Mara Chen"],
        "setting": "an apartment roof above a crowded summer avenue",
        "idea": "A careful child builds one last kite with their older sister before she leaves for a distant school.",
        "details": ["red kite", "summer storm"],
    },
)

image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install(
        "lm-eval==0.4.9",
        "torch>=2.6,<2.8",
        "transformers>=4.51,<4.58",
        "accelerate>=1.6,<2",
        "sentencepiece>=0.2,<0.3",
        "protobuf>=5,<7",
        "langdetect>=1.0.9,<2",
        "immutabledict>=4,<5",
    )
)
app = modal.App(APP_NAME)


def story_prompt(item: dict[str, Any]) -> str:
    names = " and ".join(item["names"])
    details = ", ".join(item["details"])
    return (
        "Write a short, complete story in Markdown.\n"
        f"Genre: {item['genre']}\n"
        f"Requested scenes: {item['scene_count']}\n"
        f"Main characters: {names}\n"
        f"Setting: {item['setting']}\n"
        f"Story idea: {item['idea']}\n"
        f"Include: {details}.\n\n"
        "Output contract: begin with one Markdown title, then exactly the requested "
        "number of headings formatted `### Scene 01:` through the final scene. "
        "Give each scene a complete paragraph and resolve the central problem by "
        "the final scene. Do not add commentary outside the story."
    )


def extract_text(tokenizer: Any, output: Any, prompt_length: int) -> str:
    new_tokens = output[0, prompt_length:]
    return tokenizer.decode(new_tokens, skip_special_tokens=True).strip()


def score_story(item: dict[str, Any], text: str) -> dict[str, Any]:
    lowered = text.casefold()
    headings = re.findall(
        r"^###\s+Scene\s+\d+\s*:?[^\n]*$",
        text,
        re.IGNORECASE | re.MULTILINE,
    )
    names_retained = all(
        any(
            variant in lowered
            for variant in (
                name.casefold(),
                name.split()[0].casefold() if len(name.split()) > 1 else "",
            )
            if variant
        )
        for name in item["names"]
    )
    details_retained = sum(
        detail.casefold() in lowered for detail in item["details"]
    )
    exact_scene_count = len(headings) == int(item["scene_count"])
    has_title = bool(re.search(r"^#\s+\S+", text, re.MULTILINE))
    contract_pass = names_retained and exact_scene_count
    return {
        "names_retained": names_retained,
        "details_retained": details_retained,
        "exact_scene_count": exact_scene_count,
        "has_title": has_title,
        "story_contract_pass": contract_pass,
        "scene_count_observed": len(headings),
    }


@app.function(
    image=image,
    gpu=GPU,
    timeout=4 * 60 * 60,
    memory=32_768,
    env={"HF_HOME": "/root/.cache/huggingface"},
)
def run_story_focus() -> dict[str, Any]:
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    if not torch.cuda.is_available():
        raise RuntimeError("A CUDA device is required for the story comparison")

    started = datetime.now(UTC).isoformat()
    model_results: dict[str, Any] = {}
    fables_samples: list[dict[str, Any]] = []

    for spec in MODELS:
        timer = time.perf_counter()
        tokenizer = AutoTokenizer.from_pretrained(
            spec["repo"], revision=spec["revision"], trust_remote_code=False
        )
        model = AutoModelForCausalLM.from_pretrained(
            spec["repo"],
            revision=spec["revision"],
            torch_dtype=torch.bfloat16,
            device_map="auto",
            trust_remote_code=False,
        )
        model.eval()
        item_results: list[dict[str, Any]] = []
        for item in PROMPTS:
            prompt = story_prompt(item)
            if hasattr(tokenizer, "apply_chat_template") and tokenizer.chat_template:
                encoded = tokenizer.apply_chat_template(
                    [{"role": "user", "content": prompt}],
                    add_generation_prompt=True,
                    tokenize=True,
                    return_tensors="pt",
                )
            else:
                encoded = tokenizer(prompt, return_tensors="pt").input_ids
            encoded = encoded.to(model.device)
            max_new_tokens = 1_280 if item["scene_count"] == MAX_SCENES else 768
            with torch.inference_mode():
                output = model.generate(
                    input_ids=encoded,
                    attention_mask=torch.ones_like(encoded),
                    do_sample=False,
                    max_new_tokens=max_new_tokens,
                    pad_token_id=tokenizer.eos_token_id,
                )
            text = extract_text(tokenizer, output, encoded.shape[1])
            score = score_story(item, text)
            item_results.append({"id": item["id"], **score})
            if spec["key"] == "smolgpt_fables_v1":
                fables_samples.append(
                    {
                        **item,
                        "prompt": f"{item['genre']} · {item['scene_count']} scenes · {', '.join(item['names'])}",
                        "output": text,
                    }
                )
        total = len(item_results)
        model_results[spec["key"]] = {
            "label": spec["label"],
            "repo": spec["repo"],
            "revision": spec["revision"],
            "elapsed_seconds": round(time.perf_counter() - timer, 3),
            "metrics": {
                "requested_names_retained": sum(item["names_retained"] for item in item_results),
                "detail_anchors_retained": sum(item["details_retained"] for item in item_results),
                "detail_anchor_total": total * 2,
                "exact_scene_count": sum(item["exact_scene_count"] for item in item_results),
                "titles_present": sum(item["has_title"] for item in item_results),
                "story_contract_pass": sum(item["story_contract_pass"] for item in item_results),
                "prompt_count": total,
            },
            "per_prompt": item_results,
        }
        del model, tokenizer
        torch.cuda.empty_cache()

    return {
        "schema_version": 1,
        "kind": "smolgpt_fables_story_focused_comparison",
        "run_started_utc": started,
        "run_finished_utc": datetime.now(UTC).isoformat(),
        "gpu": GPU,
        "cuda_device": torch.cuda.get_device_name(0),
        "dtype": "bfloat16",
        "decoding": {"do_sample": False, "temperature": 0, "scene_max": MAX_SCENES},
        "prompt_count": len(PROMPTS),
        "prompt_suite": [
            {
                "id": item["id"],
                "genre": item["genre"],
                "scene_count": item["scene_count"],
                "names": item["names"],
            }
            for item in PROMPTS
        ],
        "models": model_results,
        "fables_examples": fables_samples,
        "method_note": (
            "All models received the same ten story briefs and deterministic decoding. "
            "Metrics are product-focused checks for requested names, Markdown title, "
            "story anchors, and exact scene count; they are not broad language-model benchmarks."
        ),
    }


@app.local_entrypoint()
def main() -> None:
    print(json.dumps(run_story_focus.remote(), indent=2, sort_keys=True))

