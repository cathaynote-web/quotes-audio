#!/usr/bin/env python3
"""Regenerate review/data/*.json from the raw lessons in review/source.

Add a later lesson, then rebuild:

1. Daily conversation and wisdom. Drop a file in review/source/daily/.
   Name it YYYY-MM-DD.json, or YYYY-MM-DD-evening.json for an evening set.
   Shape::

       {"date": "YYYY-MM-DD",
        "conversation": [{"en": "...", "zh": "...", "note": "..."}],
        "wisdom": [{"en": "...", "zh": "...", "note": "..."}]}

   Older files sometimes omit note. author or source, if present, are kept
   with the note. The date field may also be "YYYY-MM-DD-evening".

2. Stories. Drop review/source/stories/YYYY-MM-DD.json::

       {"date", "title_en", "title_zh", "source",
        "paragraphs": [{"en", "zh"}],
        "notes": [{"term", "zh"}]}

3. Medical English. Drop review/source/medical/build-YYYY-MM-DD.py
   (or build-YYYY-MM-DD-part2.py) with top-level lists, same as the
   existing builders:

   - parts:  (english, chinese)
   - terms:  (english, abbreviation, ipa, chinese, morphemes, explanation,
              sentence, sentence_zh)
   - report: (english, ipa, chinese, morphemes, sentence, sentence_zh)
             A 7th field, if present, is how to speak the term.
   - review: (root, spoken, chinese, example_en, example_zh)

   The date is read from the filename, from date = "YYYY-MM-DD", or from
   the default string of os.environ.get("LESSON_DATE", "...").
   review/source/medical/build.py is the 2026-11-02 respiratory lesson;
   its date comes from log.txt because the script defaults to "today".

4. From the repo root run::

       python3 review/tools/build_data.py

   That rewrites review/data and generates any missing Jenny Neural MP3s
   in review/audio/<hash>.mp3 (en-US-JennyNeural, rate -10%). The same
   spoken text always uses the same hash, so a later run only calls
   edge-tts for new lines. review/tools/build_audio.py does the audio
   step alone.

5. Commit the updated files under review/data/ and review/audio/, and
   push to main. GitHub Pages serves review/ with no extra build step.
   Leave the quote MP3s at the repository root alone.
"""

from __future__ import annotations

import ast
import html
import json
import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))
import build_audio  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "review" / "source"
OUT = ROOT / "review" / "data"

CATEGORIES = [
    ("conversation", "每日會話", "conversation.json"),
    ("wisdom", "智慧語", "wisdom.json"),
    ("medical", "醫學英文", "medical.json"),
    ("stories", "小故事", "stories.json"),
]

DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")


def clean(value) -> str:
    if value is None:
        return ""
    text = html.unescape(str(value)).replace("\u00a0", " ").strip()
    return text


def slug(text: str) -> str:
    lowered = clean(text).lower()
    token = re.sub(r"[^a-z0-9]+", "-", lowered).strip("-")
    return (token[:48] or "item")


class Ids:
    def __init__(self) -> None:
        self.seen: set[str] = set()

    def make(self, category: str, date: str, section: str, en: str) -> str:
        base = f"{category}:{date}:{section}:{slug(en)}"
        item_id = base
        n = 2
        while item_id in self.seen:
            item_id = f"{base}-{n}"
            n += 1
        self.seen.add(item_id)
        return item_id


def item(
    ids: Ids,
    *,
    category: str,
    date: str,
    section: str,
    en: str,
    zh: str,
    note: str = "",
    speak: str = "",
    heading: str = "",
    ord_: int,
) -> dict:
    en, zh, note, speak, heading = map(clean, (en, zh, note, speak, heading))
    row = {
        "id": ids.make(category, date, section, en or zh),
        "category": category,
        "date": date,
        "section": section,
        "en": en,
        "zh": zh,
        "ord": ord_,
    }
    if note:
        row["note"] = note
    if speak and speak != en:
        row["speak"] = speak
    if heading:
        row["heading"] = heading
    return row


def load_json(path: Path, warnings: list[str]):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        warnings.append(f"{path.name}: invalid JSON ({exc})")
        return None


def daily_date(path: Path, data: dict) -> str:
    stem = path.stem
    inner = clean(data.get("date")) or stem
    if stem.startswith(inner) and stem != inner:
        return stem
    return inner or stem


def note_from(entry: dict) -> str:
    parts = []
    note = clean(entry.get("note"))
    if note:
        parts.append(note)
    for key in ("author", "source"):
        extra = clean(entry.get(key))
        if extra and extra not in parts:
            parts.append(extra)
    return "\n".join(parts)


def build_daily(folder: Path, warnings: list[str]) -> tuple[list[dict], list[dict]]:
    conversations: list[dict] = []
    wisdom: list[dict] = []
    ids = Ids()
    files = sorted(folder.glob("*.json"))
    if not files:
        warnings.append(f"no daily JSON files in {folder}")
    for path in files:
        data = load_json(path, warnings)
        if not isinstance(data, dict):
            if data is not None:
                warnings.append(f"{path.name}: expected an object, skipped")
            continue
        date = daily_date(path, data)
        conv = data.get("conversation")
        wis = data.get("wisdom")
        if not isinstance(conv, list) or not isinstance(wis, list):
            warnings.append(f"{path.name}: missing conversation or wisdom list")
            continue
        for index, entry in enumerate(conv):
            if not isinstance(entry, dict) or "en" not in entry or "zh" not in entry:
                warnings.append(f"{path.name}: conversation[{index}] missing en/zh")
                continue
            conversations.append(
                item(
                    ids,
                    category="conversation",
                    date=date,
                    section="line",
                    en=entry.get("en"),
                    zh=entry.get("zh"),
                    note=note_from(entry),
                    ord_=index,
                )
            )
        for index, entry in enumerate(wis):
            if not isinstance(entry, dict) or "en" not in entry or "zh" not in entry:
                warnings.append(f"{path.name}: wisdom[{index}] missing en/zh")
                continue
            wisdom.append(
                item(
                    ids,
                    category="wisdom",
                    date=date,
                    section="quote",
                    en=entry.get("en"),
                    zh=entry.get("zh"),
                    note=note_from(entry),
                    ord_=index,
                )
            )
        unknown = sorted(set(data) - {"date", "conversation", "wisdom"})
        if unknown:
            warnings.append(f"{path.name}: ignored extra keys {unknown}")
    return conversations, wisdom


def build_stories(folder: Path, warnings: list[str]) -> list[dict]:
    rows: list[dict] = []
    ids = Ids()
    files = sorted(folder.glob("*.json"))
    if not files:
        warnings.append(f"no story JSON files in {folder}")
    for path in files:
        data = load_json(path, warnings)
        if not isinstance(data, dict):
            if data is not None:
                warnings.append(f"{path.name}: expected an object, skipped")
            continue
        date = clean(data.get("date")) or path.stem
        title = clean(data.get("title_zh")) or clean(data.get("title_en")) or date
        source = clean(data.get("source"))
        heading = f"{title} · {source}" if source else title
        paragraphs = data.get("paragraphs")
        notes = data.get("notes")
        if not isinstance(paragraphs, list):
            warnings.append(f"{path.name}: missing paragraphs list")
            paragraphs = []
        if notes is None:
            notes = []
        if not isinstance(notes, list):
            warnings.append(f"{path.name}: notes is not a list")
            notes = []
        order = 0
        for index, entry in enumerate(paragraphs):
            if not isinstance(entry, dict) or "en" not in entry or "zh" not in entry:
                warnings.append(f"{path.name}: paragraphs[{index}] missing en/zh")
                continue
            rows.append(
                item(
                    ids,
                    category="stories",
                    date=date,
                    section="paragraph",
                    en=entry.get("en"),
                    zh=entry.get("zh"),
                    heading=heading,
                    ord_=order,
                )
            )
            order += 1
        for index, entry in enumerate(notes):
            if not isinstance(entry, dict):
                warnings.append(f"{path.name}: notes[{index}] is not an object")
                continue
            term = entry.get("term") or entry.get("en")
            meaning = entry.get("zh")
            if not term or not meaning:
                warnings.append(f"{path.name}: notes[{index}] missing term/zh")
                continue
            rows.append(
                item(
                    ids,
                    category="stories",
                    date=date,
                    section="vocab",
                    en=term,
                    zh=meaning,
                    heading=heading,
                    ord_=order,
                )
            )
            order += 1
    return rows


def eval_expr(node: ast.AST):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.List):
        return [eval_expr(elt) for elt in node.elts]
    if isinstance(node, ast.Tuple):
        return tuple(eval_expr(elt) for elt in node.elts)
    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "replace"
        and not node.keywords
    ):
        base = eval_expr(node.func.value)
        args = [eval_expr(arg) for arg in node.args]
        return base.replace(*args)
    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "get"
        and node.args
    ):
        # os.environ.get("LESSON_DATE", "YYYY-MM-DD") -> the default string.
        if len(node.args) >= 2:
            return eval_expr(node.args[1])
        return None
    raise ValueError(type(node).__name__)


def top_assigns(path: Path) -> dict[str, ast.AST]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    found: dict[str, ast.AST] = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    found[target.id] = node.value
    return found


def assigned_text(assigns: dict[str, ast.AST], name: str) -> str | None:
    node = assigns.get(name)
    if node is None:
        return None
    try:
        value = eval_expr(node)
    except ValueError:
        return None
    if isinstance(value, str) and DATE_RE.fullmatch(value.strip()):
        return value.strip()
    if isinstance(value, str) and name != "date":
        return clean(value)
    if name != "date" and isinstance(value, (int, float)):
        return str(value)
    if name == "date" and isinstance(value, str):
        match = DATE_RE.search(value)
        return match.group(1) if match else None
    return None


def lesson_date(path: Path, assigns: dict[str, ast.AST], sys_key: str, warnings: list[str]) -> str | None:
    match = DATE_RE.search(path.name)
    if match:
        return match.group(1)
    text = assigned_text(assigns, "date")
    if text and DATE_RE.fullmatch(text):
        return text
    log_path = path.parent / "log.txt"
    if sys_key and log_path.exists():
        for line in log_path.read_text(encoding="utf-8").splitlines():
            cols = line.split("\t")
            if len(cols) >= 2 and cols[1] == sys_key and DATE_RE.fullmatch(cols[0]):
                warnings.append(
                    f"{path.name}: date taken from log.txt ({cols[0]}, {sys_key}) "
                    "because the script defaults to today"
                )
                return cols[0]
    return None


def morpheme_line(parts) -> str:
    if not isinstance(parts, (list, tuple)):
        return ""
    bits = []
    for pair in parts:
        if isinstance(pair, (list, tuple)) and len(pair) >= 2:
            bits.append(f"{clean(pair[0])} {clean(pair[1])}".strip())
    return "、".join(bit for bit in bits if bit)


def term_note(ipa: str, abbrev: str, explanation: str, morphemes) -> str:
    lines = []
    spoken = []
    if ipa:
        spoken.append(f"/{clean(ipa)}/")
    if abbrev:
        spoken.append(f"（{clean(abbrev)}）")
    if spoken:
        lines.append("".join(spoken))
    if explanation:
        lines.append(clean(explanation))
    morph = morpheme_line(morphemes)
    if morph:
        lines.append("字根：" + morph)
    return "\n".join(lines)


def list_of(assigns: dict[str, ast.AST], name: str, path: Path, warnings: list[str]) -> list:
    node = assigns.get(name)
    if node is None:
        return []
    try:
        value = eval_expr(node)
    except ValueError as exc:
        warnings.append(f"{path.name}: could not read {name} ({exc})")
        return []
    if not isinstance(value, list):
        warnings.append(f"{path.name}: {name} is not a list")
        return []
    return value


def infer_legacy_system(path: Path) -> tuple[str, str, str]:
    text = path.read_text(encoding="utf-8")
    zh = ""
    en = ""
    match = re.search(r"醫學英文 \{date\} ([^<\n]+)", text)
    if match:
        zh = clean(match.group(1))
    match = re.search(r"([A-Za-z][A-Za-z &/-]{2,40}) · \{date\}", text)
    if match:
        en = clean(match.group(1))
    key = "cardiovascular" if "心血管" in zh or "Cardio" in en else ""
    return zh, en, key


def build_medical(folder: Path, warnings: list[str]) -> list[dict]:
    rows: list[dict] = []
    ids = Ids()
    scripts = sorted(folder.glob("build*.py"))
    if not scripts:
        warnings.append(f"no medical build scripts in {folder}")
    parsed: list[tuple[Path, dict]] = []
    for path in scripts:
        try:
            assigns = top_assigns(path)
        except SyntaxError as exc:
            warnings.append(f"{path.name}: Python syntax error ({exc})")
            continue
        if not any(name in assigns for name in ("parts", "terms", "report", "review")):
            warnings.append(f"{path.name}: no parts/terms/report/review lists, skipped")
            continue
        parsed.append((path, assigns))

    sys_keys = []
    for _path, assigns in parsed:
        key = assigned_text(assigns, "SYS_KEY") or ""
        sys_keys.append(key)
    part2_keys = {
        key
        for (path, _assigns), key in zip(parsed, sys_keys)
        if "part2" in path.name and key
    }

    for (path, assigns), sys_key in zip(parsed, sys_keys):
        sys_zh = assigned_text(assigns, "SYS_ZH") or ""
        sys_en = assigned_text(assigns, "SYS_EN") or ""
        lesson_no = assigned_text(assigns, "LESSON_NO") or ""
        if not sys_zh and not sys_en:
            sys_zh, sys_en, guessed = infer_legacy_system(path)
            sys_key = sys_key or guessed
            if sys_zh or sys_en:
                warnings.append(
                    f"{path.name}: no SYS_ZH/SYS_EN variables; used the page title "
                    f"({sys_zh} / {sys_en})"
                )
        if not lesson_no:
            match = re.search(r"第\s*(\d+)\s*課", path.read_text(encoding="utf-8"))
            if match:
                lesson_no = match.group(1)
        date = lesson_date(path, assigns, sys_key, warnings)
        if not date:
            warnings.append(f"{path.name}: no lesson date, skipped")
            continue
        if "part2" in path.name:
            part = "下篇"
        elif sys_key and sys_key in part2_keys:
            part = "上篇"
        else:
            part = ""
        title_bits = []
        if lesson_no:
            title_bits.append(f"第 {lesson_no} 課")
        if sys_zh and sys_en:
            title_bits.append(f"{sys_zh}（{sys_en}）")
        elif sys_zh or sys_en:
            title_bits.append(sys_zh or sys_en)
        if part:
            title_bits.append(part)
        heading = " · ".join(title_bits)
        order = 0

        def add(**kwargs) -> None:
            nonlocal order
            rows.append(item(ids, category="medical", date=date, heading=heading, ord_=order, **kwargs))
            order += 1

        for index, pair in enumerate(list_of(assigns, "parts", path, warnings)):
            if not isinstance(pair, (list, tuple)) or len(pair) < 2:
                warnings.append(f"{path.name}: parts[{index}] unexpected shape")
                continue
            add(section="anatomy", en=pair[0], zh=pair[1])

        for index, term in enumerate(list_of(assigns, "terms", path, warnings)):
            if not isinstance(term, (list, tuple)) or len(term) < 8:
                warnings.append(f"{path.name}: terms[{index}] expected 8 fields, got {getattr(term, '__len__', lambda: '?')()}")
                continue
            en, abbrev, ipa, zh, morphs, explanation, sentence, sentence_zh = term[:8]
            add(
                section="term",
                en=en,
                zh=zh,
                note=term_note(ipa, abbrev, explanation, morphs),
            )
            if clean(sentence) or clean(sentence_zh):
                add(
                    section="sentence",
                    en=sentence,
                    zh=sentence_zh,
                    note=f"{clean(en)} {clean(zh)}".strip(),
                )

        for index, word in enumerate(list_of(assigns, "report", path, warnings)):
            if not isinstance(word, (list, tuple)) or len(word) < 6:
                warnings.append(f"{path.name}: report[{index}] expected at least 6 fields")
                continue
            en, ipa, zh, morphs, sentence, sentence_zh = word[:6]
            speak = word[6] if len(word) >= 7 else ""
            add(
                section="report",
                en=en,
                zh=zh,
                note=term_note(ipa, "", "", morphs),
                speak=speak,
            )
            if clean(sentence) or clean(sentence_zh):
                add(
                    section="sentence",
                    en=sentence,
                    zh=sentence_zh,
                    note=f"{clean(en)} {clean(zh)}".strip(),
                )

        for index, root in enumerate(list_of(assigns, "review", path, warnings)):
            if not isinstance(root, (list, tuple)) or len(root) < 3:
                warnings.append(f"{path.name}: review[{index}] unexpected shape")
                continue
            written = root[0]
            spoken = root[1] if len(root) > 1 else ""
            meaning = root[2]
            example = root[3] if len(root) > 3 else ""
            example_zh = root[4] if len(root) > 4 else ""
            note = ""
            if clean(example):
                note = f"例：{clean(example)} {clean(example_zh)}".strip()
            add(section="root", en=written, zh=meaning, note=note, speak=spoken)
            if clean(example):
                add(
                    section="sentence",
                    en=example,
                    zh=example_zh,
                    note=f"字根 {clean(written)} {clean(meaning)}".strip(),
                )
    return rows


def summarize(rows: list[dict]) -> dict:
    dates = sorted({row["date"] for row in rows})
    return {"count": len(rows), "dates": len(dates)}


def main() -> int:
    warnings: list[str] = []
    conversations, wisdom = build_daily(SOURCE / "daily", warnings)
    stories = build_stories(SOURCE / "stories", warnings)
    medical = build_medical(SOURCE / "medical", warnings)
    grouped = {
        "conversation": conversations,
        "wisdom": wisdom,
        "medical": medical,
        "stories": stories,
    }
    all_rows = [row for rows in grouped.values() for row in rows]
    audio_map = build_audio.stamp(all_rows)
    OUT.mkdir(parents=True, exist_ok=True)
    categories = []
    for cat_id, label, filename in CATEGORIES:
        rows = grouped[cat_id]
        payload = {"id": cat_id, "zh": label, "items": rows}
        (OUT / filename).write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        summary = summarize(rows)
        categories.append({"id": cat_id, "zh": label, "file": filename, **summary})
    index = {"categories": categories, "warnings": warnings, "audio": len(audio_map)}
    (OUT / "index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    for cat in categories:
        print(f"{cat['zh']} ({cat['id']}): {cat['count']} items, {cat['dates']} dates")
    print(f"unique spoken lines: {len(audio_map)}")
    failed = build_audio.generate_missing(audio_map)
    if warnings:
        print(f"\n{len(warnings)} note(s):")
        for warning in warnings:
            print(" -", warning)
    else:
        print("\nNo parse warnings.")
    empty = [row for rows in grouped.values() for row in rows if not row["en"] or not row["zh"]]
    if empty:
        print(f"{len(empty)} items missing English or Chinese", file=sys.stderr)
        return 1
    if failed:
        print(f"{len(failed)} MP3s failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
