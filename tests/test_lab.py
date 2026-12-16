"""Offline case audit and independent outcome oracle. No model is called."""
import json
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from tools.build import ROOT, SKILL, build


def dispatch():
    return json.loads((SKILL / "references/dispatch.json").read_text(encoding="utf-8"))


def audit(c):
    records, people = c["records"], c["people"]
    if c["brief"]["initial"] not in records:
        raise ValueError("opening")
    for chain in c["model"]["paths"].values():
        if not chain or not set(chain) <= records.keys():
            raise ValueError("unreachable")
    for record in records.values():
        if not record["topics"] or not record["text"] or record["date"] > c["settings"]["date"]:
            raise ValueError("record")
    for person in people.values():
        if not set(person["knows"]) <= records.keys() or person["ref"] not in people:
            raise ValueError("knowledge")
    if len(c["learning"]["anchors"]) != 4 or len(c["learning"]["approaches"]) < 2:
        raise ValueError("rubric")
    challenges = c["learning"]["challenges"]
    if len(challenges) != 2 or len({q["who"] for q in challenges} & people.keys()) != 2:
        raise ValueError("defense")
    rule = c["rule"]
    if rule["mode"] == "verified":
        required = "issuer title url provision kind checked status effective scope exceptions impact".split()
        if not rule.get("sources") or any(not all(s.get(k) for k in required) for s in rule["sources"]):
            raise ValueError("missing primary source fields")
    elif rule["mode"] in ("internal", "hypothetical", "supplied"):
        if rule.get("source") not in records:
            raise ValueError("missing exercise source")
    elif rule["mode"] != "none":
        raise ValueError("unknown rule mode")


TAGS = {f"{rack}-{i}" for rack in "LR" for i in range(101, 107)}
PRIORITY = {tag for tag in TAGS if int(tag[2:]) <= 102}


def load_all_eligible(batch):
    checked = set(batch)
    if len(checked) != len(batch) or len(checked) > 8 or not checked <= TAGS:
        raise ValueError("invalid batch")
    return 36 + len(batch), 12 - len(batch), len(PRIORITY - checked)


class Lab(unittest.TestCase):
    def test_graph(self):
        audit(dispatch())

    def test_broken_path(self):
        case = dispatch()
        del case["records"]["D3"]
        with self.assertRaisesRegex(ValueError, "unreachable"):
            audit(case)

    def test_boundaries(self):
        case = dispatch()
        self.assertNotIn("D3", case["people"]["lea"]["knows"])
        self.assertNotIn("D4", case["people"]["bas"]["knows"])
        self.assertIn("Only Inès signs", case["brief"]["limit"])
        opening = case["records"]["D1"]["text"] + str(case["brief"])
        for leak in ("suffix", "multiplicity", "gate_key", "mixed rack", "D3"):
            self.assertNotIn(leak, opening.lower() if leak != "D3" else opening)

    def test_rule_guard(self):
        case = dispatch()
        self.assertEqual(case["rule"]["mode"], "internal")
        case["rule"] = {"mode": "verified", "sources": [{"title": "Unverified rule"}]}
        with self.assertRaisesRegex(ValueError, "primary source"):
            audit(case)

    def test_fixed_counts(self):
        c = dispatch()
        f = c["model"]["facts"]
        self.assertEqual(f["held"], len(TAGS))
        self.assertEqual(f["priority"], len(PRIORITY))
        self.assertEqual(f["pairs"], len({tag[2:] for tag in TAGS}))
        self.assertEqual(f["picked"], f["green"] + f["held"])
        self.assertEqual(f["keys"], f["picked"] - f["pairs"])
        self.assertEqual(f["capacity"], 8)
        for phrase in ("48 kits", "36 green", "12 on hold"):
            self.assertIn(phrase, c["records"]["D1"]["text"])
        self.assertIn("distinct gate keys 42", c["records"]["D3"]["text"])

    def test_paths_to_different_outcomes(self):
        self.assertEqual(load_all_eligible([]), (36, 12, 4))
        self.assertEqual(load_all_eligible(sorted(TAGS)[:4]), (40, 8, 2))
        self.assertEqual(load_all_eligible(list(PRIORITY)), (40, 8, 0))
        for size in range(9):
            for batch in combinations(TAGS, size):
                loaded, held, missed = load_all_eligible(batch)
                self.assertEqual(loaded + held, 48)
                self.assertLessEqual(loaded, 44)
                self.assertTrue(0 <= missed <= min(4, held))
        for batch in (sorted(TAGS)[:9], ["L-101"] * 2, ["unknown"]):
            with self.assertRaises(ValueError):
                load_all_eligible(batch)

    def test_distributions(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            build(out)
            play = (out / "PLAY.md").read_text(encoding="utf-8")
            with ZipFile(out / "data-governance-lab.zip") as z:
                self.assertIsNone(z.testzip())
                manifest = json.loads(z.read(".codex-plugin/plugin.json"))
                market = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
                self.assertEqual(manifest["name"], market["plugins"][0]["name"])
                for file in SKILL.rglob("*"):
                    if file.is_file():
                        raw = z.read("skills/run-lab/" + file.relative_to(SKILL).as_posix())
                        self.assertEqual(raw, file.read_bytes())
                        self.assertIn(raw.decode(), play)

class Focus(unittest.TestCase):
    def test_pm_focus(self):
        c = json.loads((SKILL / "references/lume.json").read_text(encoding="utf-8"))
        audit(c)
        self.assertEqual(c["settings"]["role"], "project manager")
        self.assertEqual(c["rule"]["mode"], "hypothetical")
        self.assertIn("fictional", c["records"][c["rule"]["source"]]["status"])
        self.assertIn("Jo alone", c["brief"]["limit"])
        self.assertIn("tomorrow", c["records"]["E"]["text"])
        self.assertNotIn("E", c["people"]["kim"]["knows"])
        c["rule"]["source"] = "missing"
        with self.assertRaisesRegex(ValueError, "exercise source"):
            audit(c)
