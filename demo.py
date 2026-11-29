"""Replay a fictional subtitle request through the recovered host workflow."""
import io
import json
import struct
from host import run

example = {"version": 1, "type": "subtitle-text",
           "srt": "1\n00:00:01,000 --> 00:00:04,000\nFictional captions.\n"}
body = json.dumps(example).encode()
out = io.BytesIO()
assert run(io.BytesIO(struct.pack("<I", len(body)) + body), out) == 0
print(json.loads(out.getvalue()[4:])["text"], end="")
