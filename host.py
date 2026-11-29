"""Offline YTKit native-message replay for synthetic subtitle inputs."""
import json
import re
import struct
import sys

MAX_FRAME = 256_000

def srt_to_txt(srt):
    lines, last = [], None
    for block in re.split(r"\n\s*\n", srt.replace("\r", "")):
        for ln in block.split("\n"):
            ln = ln.strip()
            if not ln or ln.isdigit() or "-->" in ln:
                continue
            ln = re.sub(r"<[^>]+>", "", ln).strip()
            if ln and ln != last:  # otomatik altyazidaki tekrar satirlarini at
                lines.append(ln)
                last = ln
    text = " ".join(lines)
    text = re.sub(r"\s+", " ", text)
    return re.sub(r"([.!?])\s+", r"\1\n", text).strip() + "\n"

def answer(request):
    if not isinstance(request, dict) or request.get("version") != 1:
        return {"ok": False, "error": "Unsupported message version"}
    srt = request.get("srt")
    if request.get("type") != "subtitle-text" or not isinstance(srt, str):
        return {"ok": False, "error": "Expected subtitle-text and a string"}
    return {"ok": True, "text": srt_to_txt(srt)}

def run(source, sink):
    while header := source.read(4):
        if len(header) != 4:
            return 2
        size = struct.unpack("<I", header)[0]
        if not 0 < size <= MAX_FRAME:
            return 2
        body = source.read(size)
        if len(body) != size:
            return 2
        try:
            result = answer(json.loads(body))
        except (UnicodeError, ValueError, RecursionError):
            result = {"ok": False, "error": "Invalid JSON message"}
        response = json.dumps(result).encode()
        sink.write(struct.pack("<I", len(response)))
        sink.write(response)
        sink.flush()
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.stdin.buffer, sys.stdout.buffer))
