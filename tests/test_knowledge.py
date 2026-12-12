"""Integrační test hooku. Spouští jen lokální Python v dočasném HOME."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


HOOK = Path(__file__).resolve().parents[1] / "plugins/workshop/hooks/knowledge.py"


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
        self.assertEqual(list(vystup), ["systemMessage"])
        self.assertIn("/knowledge audit", vystup["systemMessage"])
        self.assertIn("nasazení", vystup["systemMessage"])
        self.assertFalse(self.spust("schema.prisma"))
        self.assertIn("databáze", self.spust("db/migrations/01/up.sql", "druha", tool_name="Write"))
        self.assertIn("databáze", self.spust("schema.prisma", "treti"))
        self.assertTrue(all(p.stat().st_size == 0 for p in self.home.rglob("*.knowledge")))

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
