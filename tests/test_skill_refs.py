"""Every skill a rule names exists.

oh's rules name skills as `<plugin>:<skill>`. A name whose plugin is one of
oh's own must resolve to `plugins/<plugin>/skills/<skill>/SKILL.md`; a name
from another plugin oh knows (the factory's sugarhouse plugin, brandkit,
cartographer) must be one of that plugin's skills, listed here. compound-v
was retired into the sugarhouse plugin, so no rule may name it. Other `a:b`
text (CSS classes such as `lg:drawer-open`, URLs, times) is ignored: only
known plugin prefixes are checked. The README's changelog is history and is
left out.
"""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXTERNAL = {
    "sugarhouse": {
        "goals", "rough-edges", "plan", "plan-review", "interrogate", "review",
        "review-loop", "followup", "pull-requests", "release", "testing", "next",
    },
    "brandkit": {"brand", "design"},
    "cartographer": {"cartographer", "cartographer-setup", "explain"},
}
RETIRED = {"compound-v", "grugg"}
OWN = {p.name for p in (ROOT / "plugins").iterdir() if p.is_dir()}
PREFIXES = sorted(OWN | set(EXTERNAL) | RETIRED, key=len, reverse=True)
REF = re.compile(r"(?<![\w/.-])(" + "|".join(map(re.escape, PREFIXES)) + r"):([a-z][a-z0-9-]*)")
INSTALL = re.compile(r"[\w-]+@(?:" + "|".join(map(re.escape, sorted(RETIRED))) + r")\b")


def sources():
    yield from sorted((ROOT / "plugins").rglob("*.md"))
    for name in ("AGENTS.md", "CLAUDE.md", "README.md"):
        if (ROOT / name).exists():
            yield ROOT / name


def text_of(path: pathlib.Path) -> str:
    text = path.read_text(encoding="utf-8")
    if path.name == "README.md":
        text = text.split("\n## Changelog", 1)[0]
    return text


def problems():
    found = []
    for path in sources():
        rel = path.relative_to(ROOT)
        text = text_of(path)
        for n, line in enumerate(text.splitlines(), 1):
            for plugin, skill in REF.findall(line):
                if plugin in RETIRED:
                    found.append(f"{rel}:{n}: {plugin}:{skill} names a retired plugin")
                elif plugin in OWN:
                    if not (ROOT / "plugins" / plugin / "skills" / skill / "SKILL.md").exists():
                        found.append(f"{rel}:{n}: {plugin}:{skill} is not a skill in this repository")
                elif skill not in EXTERNAL[plugin]:
                    found.append(f"{rel}:{n}: {plugin}:{skill} is not a skill that plugin has")
            for hit in INSTALL.findall(line):
                found.append(f"{rel}:{n}: {hit} installs from a retired marketplace")
    return found


class SkillRefs(unittest.TestCase):
    def test_every_named_skill_exists(self):
        self.assertEqual(problems(), [])

    def test_the_check_can_fail(self):
        line = "see `oh:nope`, `sugarhouse:nope`, `compound-v:plan`, `lg:drawer-open` and `oh:mise`"
        hits = [f"{p}:{s}" for p, s in REF.findall(line)]
        self.assertEqual(hits, ["oh:nope", "sugarhouse:nope", "compound-v:plan", "oh:mise"])


if __name__ == "__main__":
    unittest.main()
