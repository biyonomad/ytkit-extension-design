import io
import json
import struct
import unittest
from host import answer, run, srt_to_txt


class HostTests(unittest.TestCase):
    def test_original_subtitle_cleanup(self):
        self.assertEqual(srt_to_txt("1\n00:00:01,000 --> 00:00:04,000\n<i>Hello.</i>\n<i>Hello.</i>"), "Hello.\n")

    def test_invalid_operation(self):
        self.assertFalse(answer({"version": 1, "type": "unknown"})["ok"])

    def test_bounded_framing(self):
        self.assertEqual(run(io.BytesIO(struct.pack("<I", 500_000)), io.BytesIO()), 2)
        self.assertEqual(run(io.BytesIO(struct.pack("<I", 1) + b"x"), io.BytesIO()), 0)
