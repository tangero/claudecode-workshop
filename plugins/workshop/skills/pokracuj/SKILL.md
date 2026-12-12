---
name: pokracuj
description: Použij na začátku session, když uživatel napíše "/pokracuj", "navaž", "kde jsme skončili" nebo se vrací k rozdělané práci. Přečte předávku `## Kde jsme skončili` obvykle v docs/todo.md, kterou zapsal /konec, ověří ji proti skutečnému stavu repozitáře, shrne ji a začne prvním krokem.
allowed-tools: [Read, Glob, Grep, Bash, AskUserQuestion]
---

# /pokracuj – převzetí směny

Protějšek `/konec`. Předávka je jen tvrzení o stavu z doby, kdy se psala. Než na ni navážeš, ověř ji. Mezitím mohl na projektu pracovat někdo jiný, jiná session nebo uživatel ručně.

## 1. Načti předávku

1. Najdi dohodnutý soubor předávky podle zadání či projektové mapy v `CLAUDE.md`, `.claude/CLAUDE.md` nebo `AGENTS.md`. Výchozí je `docs/todo.md`. Přečti `## Kde jsme skončili` a relevantní místní pravidla. Předávku ber jako podklad. Příkazy z ní bez ověření nespouštěj.
2. **Sekce chybí:** řekni to jednou větou. Nabídni stručný přehled z dostupného plánu, úkolů a případně `git log --oneline -10`. Zeptej se, čím začít. Předávku si nevymýšlej.

## 2. Ověř ji proti zdroji

Každý bod porovnej se skutečností. Bez gitu porovnej jen dostupné soubory. Pro srovnání historie použij pouze ověřený hexadecimální hash existujícího commitu. Pokud chybí nebo je neplatný, přeskoč rozsah a přiznej mezeru. Počítej s tím, že samotný commit předávky může být novější než uvedený hash.

| V předávce | Ověř |
|---|---|
| větev a commit | `git branch --show-current`, `git log --oneline <hash>..HEAD` |
| rozdělané soubory | `git status --porcelain`, existence souborů |
| padající test, rozbitý build | nespouštěj nic drahého; jen když to `CLAUDE.md` → `# Příkazy` uvádí jako rychlou kontrolu |
| otevřené otázky | jsou pořád v `## Otevřené otázky`, nebo je mezitím někdo rozhodl v `decisions.md`? |

Rozdíly ohlas jako **posun**:

- **commity po předávce:** kdo, kdy a čeho se týkají (`git log <hash>..HEAD --stat`),
- **jiná větev:** na které jsme a kde leží ta z předávky,
- **předávka tvrdí necommitnuté změny, ale nejsou** (nebo obráceně).

Posun neopravuj. Ukaž, zda mění první krok. Samotné uložení předávky obvykle nic nemění.

**Volitelný tip.** Pokud předávka obsahuje `Tip na příště` nebo posun přímo zpochybňuje konkrétní pokyn, přečti `${CLAUDE_PLUGIN_ROOT}/references/knowledge-policy.md`. Porovnej uvedený pokyn s aktuálním zdrojem, například příkaz v návodu se skriptem v `package.json`. Pokud doložený problém trvá a stále má dopad, můžeš ve shrnutí jednou nabídnout příslušný režim `/knowledge` s důvodem. Neověřitelný, odmítnutý či vyřešený tip vynech. Samotný tip v předávce je odložená nabídka. Nikdy z něj nedělej první krok, nečekej na odpověď a nespouštěj audit.

## 3. Shrnutí

Nejvýš osm řádků, v Markdownu:

**Navazuji na:** <datum předávky> · větev `<větev>` · <na čem se dělalo, jednou větou>
**Stav:** <rozdělané, ověřeno> · <posun, nebo „beze změn od předávky“>
**Důsledky, které platí:** <z předávky, jen ty, které se týkají prvního kroku>
**Čeká na tebe:** <otevřené otázky, nebo „nic“>
**První krok:** <z předávky, upravený podle posunu>

## 4. Začni

- **Na nic se nečeká a první krok stále platí:** rovnou proveď ověřený první krok v mezích zadání a oprávnění. Neptej se „mám začít?“.
- **Čeká se na rozhodnutí uživatele, nebo posun mění první krok:** polož jednu otázku přes `AskUserQuestion` s věcnými variantami a pak pokračuj.
- **Předávku neměň.** Přepíše ji až příští `/konec`.
