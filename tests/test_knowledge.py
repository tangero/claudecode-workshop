"""Kontrola propojení skillů a lokální integrační testy hooku v dočasném HOME."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/workshop"
HOOK = PLUGIN / "hooks/knowledge.py"


class KnowledgeSkills(unittest.TestCase):
    def test_spolecna_pravidla_v_balicku(self):
        katalog = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        zdroj = next(p["source"] for p in katalog["plugins"] if p["name"] == "workshop")
        cesta = "references/knowledge-policy.md"
        self.assertTrue((ROOT / zdroj / cesta).is_file())
        for jmeno in ("knowledge", "konec", "pokracuj", "pruvodce", "oponentura", "codex-review"):
            with self.subTest(skill=jmeno):
                text = (ROOT / zdroj / "skills" / jmeno / "SKILL.md").read_text()
                self.assertIn("${CLAUDE_PLUGIN_ROOT}/" + cesta, text)

    def test_knowledge_spousti_uzivatel(self):
        text = (PLUGIN / "skills/knowledge/SKILL.md").read_text()
        hlavicka = text.split("---", 2)[1]
        self.assertIn("disable-model-invocation: true", hlavicka.splitlines())


class KnowledgeHook(unittest.TestCase):
    def setUp(self):
        home = tempfile.TemporaryDirectory()
        self.addCleanup(home.cleanup)
        self.home = Path(home.name)

    def spust(self, cesta, session="test", zapnuto=True, **zmeny):
        data = dict(hook_event_name="PostToolUse", tool_name="Edit",
                    session_id=session, tool_input={"file_path": cesta})
        data.update(zmeny)
        return subprocess.run(
            [sys.executable, "-I", str(HOOK)], input=json.dumps(data),
            text=True, capture_output=True, check=True,
            env=dict(os.environ, HOME=str(self.home),
                     WORKSHOP_KNOWLEDGE="1" if zapnuto else "0"),
        ).stdout

    def test_jednou_za_session(self):
        vystup = json.loads(self.spust("/projekt s mezerami/wrangler.jsonc"))
        kontext = vystup["hookSpecificOutput"]
        self.assertEqual(kontext["hookEventName"], "PostToolUse")
        self.assertIn("nasazení", kontext["additionalContext"])
        self.assertNotIn("projekt s mezerami", json.dumps(vystup))
        self.assertIn("/knowledge audit", vystup["systemMessage"])
        self.assertIn("nasazení", vystup["systemMessage"])
        self.assertFalse(self.spust("schema.prisma"))
        self.assertIn("databáze", self.spust("db/migrations/01/up.sql", "druha", tool_name="Write"))
        self.assertIn("databáze", self.spust("schema.prisma", "treti"))
        self.assertTrue(all(p.stat().st_size == 0 for p in self.home.rglob("*.knowledge")))

    def test_kontext_obsahuje_jen_tema(self):
        prvni = self.spust("db/migrations/soukrome.sql")
        druha = self.spust("schema.prisma", "druha")
        self.assertEqual(prvni, druha)
        kontext = json.loads(prvni)["hookSpecificOutput"]["additionalContext"]
        self.assertIn("databáze", kontext)
        self.assertNotIn("soukrome", prvni)

    def test_potichu(self):
        for cesta in ["docs/README.md", "wrangler.toml.example", "migrations/notes.md", "query.sql"]:
            self.assertFalse(self.spust(cesta))
        for volby in [dict(session="../ven"), dict(agent_id="vedlejsi"), dict(zapnuto=False),
                      dict(tool_input=None), dict(tool_name="Read"),
                      dict(hook_event_name="PostToolUseFailure")]:
            self.assertFalse(self.spust("vercel.json", **volby))
        self.assertFalse(list(self.home.iterdir()))
        self.assertIn("/knowledge audit", self.spust("vercel.json"))

    def test_nepristupny_stav(self):
        (self.home / ".claude").touch()
        self.assertFalse(self.spust("wrangler.toml"))
