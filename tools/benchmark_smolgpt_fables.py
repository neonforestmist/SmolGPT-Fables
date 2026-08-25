"""Run a reproducible general-task comparison on Modal.

This evaluates SmolGPT-Fables v1 and its exact SmolLM2 base on the same
zero-shot lm-evaluation-harness tasks. The result is intentionally separate
from the Studio's 60-prompt story-behavior suite.

Run with the Modal profile configured in your local environment:

    modal run tools/benchmark_smolgpt_fables.py

The published comparison uses a fixed ``--limit 64`` cap per task so the
three-model run stays practical on one GPU. For a quick smoke run, add
``--limit 8``. The cap is recorded in the JSON report and is not a claim of
full-test-set performance.
"""

from __future__ import annotations

import json
import time
from datetime import UTC, datetime
from typing import Any

import modal


APP_NAME = "smolgpt-fables-benchmark"
GPU = "A10G"
TASKS = ("ifeval", "hellaswag", "arc_easy", "piqa", "winogrande", "mmlu")
HARNESS_VERSION = "0.4.9"
DEFAULT_LIMIT = 64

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

image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install(
        f"lm-eval=={HARNESS_VERSION}",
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


@app.function(
    image=image,
    gpu=GPU,
    timeout=4 * 60 * 60,
    memory=32_768,
    env={"HF_HOME": "/root/.cache/huggingface"},
)
def run_benchmark(limit: int | None = None) -> dict[str, Any]:
    from importlib.metadata import version as package_version
    from lm_eval import evaluator
    import torch

    if not torch.cuda.is_available():
        raise RuntimeError("A CUDA device is required for the Modal benchmark")

    run_started = datetime.now(UTC).isoformat()
    measured: dict[str, Any] = {}
    for spec in MODELS:
        started = time.perf_counter()
        result = evaluator.simple_evaluate(
            model="hf",
            model_args=(
                f"pretrained={spec['repo']},"
                f"revision={spec['revision']},"
                "dtype=bfloat16,trust_remote_code=False"
            ),
            tasks=list(TASKS),
            num_fewshot=0,
            batch_size="auto",
            device="cuda:0",
            limit=limit,
            apply_chat_template=True,
            log_samples=False,
            gen_kwargs="temperature=0",
        )
        measured[spec["key"]] = {
            "label": spec["label"],
            "repo": spec["repo"],
            "revision": spec["revision"],
            "elapsed_seconds": round(time.perf_counter() - started, 3),
            "results": result.get("results", {}),
            "versions": result.get("versions", {}),
        }

    return {
        "schema_version": 1,
        "kind": "smolgpt_fables_general_benchmark",
        "run_started_utc": run_started,
        "run_finished_utc": datetime.now(UTC).isoformat(),
        "gpu": GPU,
        "cuda_device": torch.cuda.get_device_name(0),
        "dtype": "bfloat16",
        "harness": "lm-evaluation-harness",
        "harness_version_requested": HARNESS_VERSION,
        "harness_version_installed": package_version("lm-eval"),
        "tasks": list(TASKS),
        "num_fewshot": 0,
        "limit": limit,
        "apply_chat_template": True,
        "models": measured,
        "method_note": (
            "All models were evaluated in one Modal A10G job with the same "
            "harness, task revisions, zero-shot setting, generation configuration, "
            "and fixed per-task example cap. This is a quick measured comparison, "
            "not a full-test-set leaderboard run."
        ),
    }


@app.local_entrypoint()
def main(limit: int = DEFAULT_LIMIT) -> None:
    print(json.dumps(run_benchmark.remote(limit=limit), indent=2, sort_keys=True))

