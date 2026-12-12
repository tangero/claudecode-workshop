# Co kam patří

Při kontrole v kroku 4 [předávky](SKILL.md) vycházej ze [společných pravidel](../../references/knowledge-policy.md). Tabulky ukazují, kde hledat. Změna v session je podnět ke kontrole. O potřebě zápisu rozhoduje i to, co už vyřešil `/knowledge` nebo jiný nástroj.

Použij místní názvy a skutečný vstup do projektu včetně `AGENTS.md` či `.claude/CLAUDE.md`. Prověř i související soubory v projektové mapě. Chybějící části vzoru přeskoč. Zvlášť vyřeš místo pro předávku podle `/konec`.

## Od souboru k session

| Soubor | Co při kontrole ověřit |
|---|---|
| `CLAUDE.md` → `# Projekt` | změnilo se, co projekt je nebo pro koho je |
| `CLAUDE.md` → `# Příkazy` | uvedené příkazy jsou platné a odkazují na správný postup |
| `CLAUDE.md` → `# Kde co je` | vznikl, přesunul se nebo zanikl soubor či složka, které má Claude znát |
| `CLAUDE.md` → `# Pravidla` | pokyny stále platí pro celý projekt a nedublují místní pravidla nebo automatické kontroly |
| `README.md` | změnilo se, co projekt umí nebo jak se spouští a zda odpovídá návod pro uživatele |
| `.claude/settings.json` | uživatel opakovaně schvaloval tentýž příkaz a řekl, ať se už neptá – navrhni pravidlo (zápis jen s jeho souhlasem) |
| `docs/PRD.md` | změnilo se zadání: co se staví, pro koho, co je v rozsahu a co mimo |
| `docs/PLAN.md` | úkoly se odpracovaly (odškrtnout `[x]`), nebo se plán rozešel se skutečností |
| `docs/todo.md` | aktualizuj dohodnuté úkoly a odstraň splněné. Sekci `## Kde jsme skončili` přepiš pouze v dohodnutém souboru předávky |
| `docs/decisions.md` | chybí důvod důležité volby nebo se změnila platnost dřívějšího rozhodnutí |
| `docs/gotchas.md` | narazilo se na záludnost, chybu nástroje nebo obejití, které z kódu nevyčtete |
| `docs/design.md` | změnilo se designové pravidlo: barvy, typografie, komponenty, rozvržení |
| `docs/readers.md` | zjistilo se něco o čtenářích: persona, návštěvnost, chování, potřeba |
| `docs/inputs.md` | přibyl nebo se změnil vstupní soubor či zdroj dat, jeho formát nebo pravidla přístupu |

## Od položky k souboru

| Co jsi našel | Kam to patří |
|---|---|
| Trvalé poučení, rozhodnutí, pravidlo či záludnost | rozhodni podle [společných pravidel](../../references/knowledge-policy.md), včetně možnosti nic dalšího nezapisovat |
| Odložený úkol, u kterého je rozhodnuto, že se udělá | `docs/todo.md` |
| Nápad, který chce uživatel uchovat | `docs/todo.md` → `## Nápady (nerozhodnuto)` |
| Otevřená otázka (známé neznámé) | `docs/todo.md` → `## Otevřené otázky`: otázka · co chybí · jak se to zjistí |
| Hotový úkol | odškrtnout v `docs/PLAN.md`, smazat z `docs/todo.md` |
| Změna zadání | `docs/PRD.md` |
| Designové pravidlo | `docs/design.md` |
| Poznatek o čtenářích webu | `docs/readers.md` |
| Vstupní data a přístup k nim | `docs/inputs.md` |
| Obecný poznatek mimo projekt | znalostní báze – jen pokud ji `CLAUDE.md` uvádí a uživatel souhlasí |

## Jak zápis v souboru dopadne

| Nález | Pole matice | Co uděláš |
|---|---|---|
| chybí potřebný zápis | neznámé známé | doplň v dohodnutém rozsahu |
| v souboru je, ale session to vyvrátila | mylně známé | přepiš na platné znění, starou větu nenech vedle |
| v souboru je jako fakt, ale nikdo to neověřil | mylně známé | ověř proti zdroji, jinak uveď v předávce jako neověřené |
| je to na dvou místech | – | ověř rozdíly a výjimky. Sjednocení mimo rozsah předávky jen navrhni |
| je to ve špatném souboru | – | přesun mimo rozsah předávky jen navrhni |
| je to tam a platí | známé známé | nic |
