"""Po vybrané úpravě připomeň /knowledge nejvýš jednou za session."""

import json
import os
import re
import sys
from pathlib import Path


def duvod(cesta):
    if cesta.name in {"wrangler.toml", "wrangler.json", "wrangler.jsonc", "vercel.json"}:
        return "nasazení", "Změnila se konfigurace nasazení. Platí ještě návod k nasazení?"
    if cesta.name == "schema.prisma" or (
        cesta.suffix == ".sql" and "migrations" in cesta.parts
    ):
        return "databáze", "Změnilo se schéma nebo migrace. Platí ještě návod k přípravě databáze?"
    return None


def upozorneni(udalost, stav):
    if (udalost.get("hook_event_name") != "PostToolUse"
            or udalost.get("tool_name") not in ("Write", "Edit")
            or udalost.get("agent_id")):
        return None

    session = udalost.get("session_id")
    vstup = udalost.get("tool_input")
    if not isinstance(session, str) or not re.fullmatch(r"[a-zA-Z0-9_-]{1,128}", session):
        return None
    cesta = vstup.get("file_path") if isinstance(vstup, dict) else None
    if not isinstance(cesta, str):
        return None
    tip = duvod(Path(cesta))
    if not tip:
        return None
    tema, zprava = tip

    # I při souběžných úpravách připomene příkaz jen první hook.
    stav.mkdir(parents=True, exist_ok=True)
    try:
        (stav / f"{session}.knowledge").touch(exist_ok=False)
    except FileExistsError:
        return None
    # systemMessage vidí uživatel. Claude potřebuje vědět, že tip už dostal.
    return {
        "systemMessage": zprava + " Až dokončíte úpravy, zkuste /knowledge audit.",
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": (
                f"Uživatel už dostal tip na /knowledge audit {tema}. "
                "Tip pro toto téma neopakuj a audit sám nespouštěj."
            ),
        },
    }


def main():
    if os.environ.get("WORKSHOP_KNOWLEDGE") == "0":
        return
    try:
        udalost = json.load(sys.stdin)
        if isinstance(udalost, dict):
            vystup = upozorneni(udalost, Path.home() / ".claude" / "stav-kontextu")
            if vystup:
                print(json.dumps(vystup, ensure_ascii=False))
    except (ValueError, OSError):
        # Nedostupný stav ani vadný vstup nesmí rušit práci.
        return


if __name__ == "__main__":
    main()
