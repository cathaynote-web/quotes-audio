#!/usr/bin/env python3
"""Create missing review MP3s with edge-tts.

Voice and rate match the lessons: en-US-JennyNeural at -10%.
Each spoken line is stored at review/audio/<sha256[:20]>.mp3.
The same text always maps to the same file, so a later run only
synthesizes lines that are not on disk yet.

Run from the repo root after review/data exists::

    python3 review/tools/build_audio.py

review/tools/build_data.py calls this automatically.
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "review" / "data"
AUDIO = ROOT / "review" / "audio"
VOICE = "en-US-JennyNeural"
RATE = "-10%"
CONCURRENCY = 6


def spoken_text(row: dict) -> str:
    return (row.get("speak") or row.get("en") or "").strip()


def audio_id(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:20]


def stamp(rows: list[dict]) -> dict[str, str]:
    """Set row['audio'] and return {hash: spoken text}."""
    mapping: dict[str, str] = {}
    for row in rows:
        text = spoken_text(row)
        if not text:
            continue
        key = audio_id(text)
        previous = mapping.get(key)
        if previous is not None and previous != text:
            raise RuntimeError(f"audio hash collision for {key}")
        mapping[key] = text
        row["audio"] = key
    return mapping


def load_map_from_data() -> dict[str, str]:
    mapping: dict[str, str] = {}
    for path in sorted(DATA.glob("*.json")):
        if path.name == "index.json":
            continue
        payload = json.loads(path.read_text(encoding="utf-8"))
        items = payload.get("items")
        if not isinstance(items, list):
            continue
        for row in items:
            if not isinstance(row, dict):
                continue
            text = spoken_text(row)
            key = row.get("audio") or (audio_id(text) if text else "")
            if not key or not text:
                continue
            previous = mapping.get(key)
            if previous is not None and previous != text:
                raise RuntimeError(f"audio hash collision for {key}")
            mapping[key] = text
    return mapping


def _probe(path: Path) -> tuple[int, int]:
    proc = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "a:0",
            "-show_entries",
            "stream=channels,bit_rate",
            "-of",
            "json",
            str(path),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    streams = json.loads(proc.stdout).get("streams") or [{}]
    stream = streams[0]
    channels = int(stream.get("channels") or 0)
    bitrate = int(stream.get("bit_rate") or 0)
    return channels, bitrate


def _compact(path: Path) -> None:
    channels, bitrate = _probe(path)
    if channels == 1 and 0 < bitrate <= 64000:
        return
    tmp = path.with_suffix(".compact.mp3")
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-i",
            str(path),
            "-ac",
            "1",
            "-ar",
            "24000",
            "-b:a",
            "48k",
            str(tmp),
        ],
        check=True,
    )
    tmp.replace(path)


async def _save_one(text: str, dest: Path, sem: asyncio.Semaphore) -> None:
    import edge_tts

    async with sem:
        last_error: Exception | None = None
        for _attempt in range(3):
            tmp = dest.with_suffix(".part.mp3")
            try:
                communicate = edge_tts.Communicate(
                    text,
                    VOICE,
                    rate=RATE,
                    max_retries=3,
                    retry_delay=1.5,
                )
                await communicate.save(str(tmp))
                if tmp.stat().st_size < 200:
                    raise RuntimeError("audio file too small")
                tmp.replace(dest)
                return
            except Exception as exc:  # network or empty file; try again
                last_error = exc
                tmp.unlink(missing_ok=True)
                await asyncio.sleep(1.5)
        assert last_error is not None
        raise last_error


async def _generate(pending: list[tuple[str, str]]) -> list[str]:
    sem = asyncio.Semaphore(CONCURRENCY)
    failed: list[str] = []
    done = 0
    total = len(pending)

    async def run(key: str, text: str) -> None:
        nonlocal done
        dest = AUDIO / f"{key}.mp3"
        try:
            await _save_one(text, dest, sem)
        except Exception as exc:
            failed.append(f"{key}: {exc}")
        done += 1
        if done % 50 == 0 or done == total:
            print(f"audio {done}/{total}", flush=True)

    await asyncio.gather(*(run(key, text) for key, text in pending))
    return failed


def generate_missing(mapping: dict[str, str] | None = None) -> list[str]:
    if mapping is None:
        mapping = load_map_from_data()
    AUDIO.mkdir(parents=True, exist_ok=True)
    pending = []
    for key, text in sorted(mapping.items()):
        dest = AUDIO / f"{key}.mp3"
        if dest.is_file() and dest.stat().st_size >= 200:
            continue
        pending.append((key, text))
    print(f"mp3 on disk: {len(mapping) - len(pending)}; to generate: {len(pending)}", flush=True)
    failed = asyncio.run(_generate(pending)) if pending else []
    referenced = set(mapping)
    for path in AUDIO.glob("*.mp3"):
        if path.stem not in referenced:
            path.unlink()
            print(f"removed unused {path.name}")
    compact_errors = []
    for key in mapping:
        path = AUDIO / f"{key}.mp3"
        if not path.is_file():
            continue
        try:
            _compact(path)
        except Exception as exc:
            compact_errors.append(f"{key}: compact failed ({exc})")
    if compact_errors:
        failed.extend(compact_errors)
    ready = sum(1 for key in mapping if (AUDIO / f"{key}.mp3").is_file())
    print(f"mp3 ready: {ready}/{len(mapping)}", flush=True)
    for line in failed:
        print(" -", line, flush=True)
    return failed


def main() -> int:
    failed = generate_missing()
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
