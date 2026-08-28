#!/usr/bin/env python3
"""Generate a story with the published SmolGPT-Fables v1 model."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


DEFAULT_MODEL_ID = "neonforestmist/smolgpt-fables"
DEFAULT_REVISION = "4245b8a4359e4490be58aaf8ac919dc371b6570e"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate a short story with SmolGPT-Fables v1.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--prompt",
        required=True,
        help="A natural-language story brief.",
    )
    parser.add_argument("--model-id", default=DEFAULT_MODEL_ID)
    parser.add_argument(
        "--revision",
        default=DEFAULT_REVISION,
        help="Pinned Hugging Face model revision.",
    )
    parser.add_argument(
        "--device",
        choices=("auto", "cpu", "cuda", "mps"),
        default="auto",
        help="Inference device. Auto prefers CUDA, then Apple MPS, then CPU.",
    )
    parser.add_argument("--max-new-tokens", type=int, default=700)
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.0,
        help="Use 0 for deterministic decoding; positive values enable sampling.",
    )
    parser.add_argument("--top-p", type=float, default=0.95)
    parser.add_argument("--seed", type=int, default=42)
    return parser


def resolve_device(requested: str) -> str:
    if requested == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA was requested, but no CUDA device is available.")
    if requested == "mps" and not torch.backends.mps.is_available():
        raise RuntimeError("MPS was requested, but Apple Metal acceleration is unavailable.")
    if requested != "auto":
        return requested
    if torch.cuda.is_available():
        return "cuda"
    if torch.backends.mps.is_available():
        return "mps"
    return "cpu"


def inference_dtype(device: str) -> torch.dtype:
    if device == "cuda":
        return torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    if device == "mps":
        return torch.float16
    return torch.float32


def build_inputs(tokenizer: object, prompt: str, device: str) -> dict[str, torch.Tensor]:
    messages = [{"role": "user", "content": prompt.strip()}]
    try:
        encoded = tokenizer.apply_chat_template(
            messages,
            add_generation_prompt=True,
            return_tensors="pt",
            return_dict=True,
        )
    except (AttributeError, TypeError, ValueError):
        encoded = tokenizer(prompt.strip(), return_tensors="pt")
    return {name: tensor.to(device) for name, tensor in encoded.items()}


def generate_story(args: argparse.Namespace) -> str:
    device = resolve_device(args.device)
    dtype = inference_dtype(device)

    tokenizer = AutoTokenizer.from_pretrained(
        args.model_id,
        revision=args.revision,
        trust_remote_code=False,
    )
    model = AutoModelForCausalLM.from_pretrained(
        args.model_id,
        revision=args.revision,
        torch_dtype=dtype,
        trust_remote_code=False,
    ).to(device)
    model.eval()

    inputs = build_inputs(tokenizer, args.prompt, device)
    prompt_length = inputs["input_ids"].shape[-1]
    do_sample = args.temperature > 0
    pad_token_id = tokenizer.pad_token_id
    if pad_token_id is None:
        pad_token_id = tokenizer.eos_token_id
    generation_options: dict[str, object] = {
        "max_new_tokens": args.max_new_tokens,
        "do_sample": do_sample,
        "pad_token_id": pad_token_id,
        "eos_token_id": tokenizer.eos_token_id,
        "use_cache": True,
    }
    if do_sample:
        generation_options.update(
            temperature=args.temperature,
            top_p=args.top_p,
        )

    torch.manual_seed(args.seed)
    if device == "cuda":
        torch.cuda.manual_seed_all(args.seed)
    with torch.inference_mode():
        output = model.generate(**inputs, **generation_options)
    story = tokenizer.decode(output[0, prompt_length:], skip_special_tokens=True).strip()
    if not story:
        raise RuntimeError("The model returned an empty generation.")
    return story


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    print(generate_story(args))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
