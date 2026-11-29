"""Build each plugin's hooks/session-start.json from its hooks/always-on.md.

Run after editing an always-on.md; `--check` fails when any JSON is stale. Both
fail when a plugin's session-start text passes BUDGET characters or bytes:
Claude Code replaces hook context over 10,000 characters with a short preview,
and Codex spills it past about 2,500 tokens (UTF-8 bytes / 4, so 10,000 bytes).
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUDGET = 9_500
# oh is the owner's personal rules only; the factory's process is the sugarhouse
# plugin's. Its always-on text stays short (plan retire-cv-160, step 4).
WORDS = {"oh": 550}


def render(source: pathlib.Path) -> str:
    payload = {
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": source.read_text(encoding="utf-8").strip(),
        }
    }
    return json.dumps(payload, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    check = "--check" in sys.argv
    stale, over = [], []
    for source in sorted(ROOT.glob("plugins/*/hooks/always-on.md")):
        target = source.with_name("session-start.json")
        expected = render(source)
        text = json.loads(expected)["hookSpecificOutput"]["additionalContext"]
        size = max(len(text), len(text.encode("utf-8")))
        print(f"{source.relative_to(ROOT)}: {size} of {BUDGET} (characters or UTF-8 bytes, whichever is larger)")
        if size > BUDGET:
            over.append(f"{source.relative_to(ROOT)} ({size})")
        words = len(text.split())
        cap = WORDS.get(source.parent.parent.name)
        if cap and words > cap:
            over.append(f"{source.relative_to(ROOT)} ({words} words, over {cap})")
        if check:
            actual = target.read_text(encoding="utf-8") if target.exists() else ""
            if actual != expected:
                stale.append(str(target.relative_to(ROOT)))
        else:
            target.write_text(expected, encoding="utf-8")
            print(f"wrote {target.relative_to(ROOT)}")
    if over:
        sys.exit(f"over the session-start budget ({BUDGET} characters, or the plugin's word cap): " + ", ".join(over))
    if stale:
        sys.exit("stale, run python3 scripts/build-hooks.py: " + ", ".join(stale))
    if check:
        print("hook outputs are up to date")
