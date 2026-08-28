from __future__ import annotations

import unittest
from unittest.mock import patch

import generate


class FakeTensor:
    def __init__(self) -> None:
        self.device = None

    def to(self, device: str) -> "FakeTensor":
        self.device = device
        return self


class FakeTokenizer:
    def __init__(self) -> None:
        self.messages = None

    def apply_chat_template(self, messages, **kwargs):
        self.messages = messages
        return {"input_ids": FakeTensor(), "attention_mask": FakeTensor()}


class GenerateTests(unittest.TestCase):
    def test_parser_exposes_a_simple_prompt_entry_point(self) -> None:
        args = generate.build_parser().parse_args(["--prompt", "A fox finds a star."])
        self.assertEqual(args.prompt, "A fox finds a star.")
        self.assertEqual(args.model_id, generate.DEFAULT_MODEL_ID)
        self.assertEqual(args.revision, generate.DEFAULT_REVISION)
        self.assertEqual(args.device, "auto")

    def test_auto_device_falls_back_to_cpu(self) -> None:
        with (
            patch.object(generate.torch.cuda, "is_available", return_value=False),
            patch.object(generate.torch.backends.mps, "is_available", return_value=False),
        ):
            self.assertEqual(generate.resolve_device("auto"), "cpu")

    def test_build_inputs_uses_the_chat_template_and_requested_device(self) -> None:
        tokenizer = FakeTokenizer()
        encoded = generate.build_inputs(tokenizer, "  Write a fable.  ", "cpu")
        self.assertEqual(
            tokenizer.messages,
            [{"role": "user", "content": "Write a fable."}],
        )
        self.assertEqual(set(encoded), {"input_ids", "attention_mask"})
        self.assertTrue(all(tensor.device == "cpu" for tensor in encoded.values()))


if __name__ == "__main__":
    unittest.main()
