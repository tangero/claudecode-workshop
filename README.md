# Claude Code workshop

Šest příkazů pro Claude Code, se kterými se práce neztrácí mezi sessions a nápady se prověří dřív, než se začnou stavět.

```
nápad / PRD ──/oponentura──► stavba ──/codex-review──► merge
                               │
                               └─ podle potřeby /knowledge

předávka mezi sezeními     /konec → /clear → /pokracuj
```

## Instalace

V terminálu jedním příkazem:

```sh
curl -fsSL https://raw.githubusercontent.com/tangero/claudecode-workshop/main/instaluj.sh | bash
```

Skript nainstaluje oba pluginy, zapne jejich automatické aktualizace a nastaví statusline. Předtím zazálohuje `~/.claude/settings.json`. Jde ho pouštět opakovaně. Kdo nechce spouštět skript z internetu, přečte si ho [tady](instaluj.sh) nebo nainstaluje balík přímo v Claude Code:

```
/plugin marketplace add tangero/claudecode-workshop
/plugin install workshop@claudecode-workshop
/plugin install bez-diffu@claudecode-workshop
/pruvodce
```

`/pruvodce` pak nabídne zapnutí automatických aktualizací a statusline. Bez něj by se plugin z cizího marketplace sám neaktualizoval.

Potřebujete Claude Code, Python 3 a git. Pro `/codex-review` navíc [GitHub CLI](https://cli.github.com) a [Codex CLI](https://github.com/openai/codex).

Po instalaci otevřete nové okno Claude Code ve svém projektu. Claude vás přivítá a nabídne `/pruvodce`, který vysvětlí postup a připraví strukturu projektu.

## Aktualizace

Probíhají samy. Claude Code se na novou verzi podívá do 10 minut po první zprávě v session a načte ji v příštím okně (nebo hned po `/reload-plugins`). Co je nového, vám Claude jednou řekne na začátku session. Seznam změn je v [CHANGELOG](plugins/workshop/CHANGELOG.md).

Ručně: `claude plugin marketplace update claudecode-workshop`.

## Příkazy

| Příkaz | Kdy | Co zanechá v projektu |
|---|---|---|
| [`/pruvodce`](plugins/workshop/skills/pruvodce/) | po instalaci, nebo kdykoli nevíte jak dál | kostru `CLAUDE.md` a `docs/`, jen se souhlasem |
| [`/oponentura`](plugins/workshop/skills/oponentura/) | před stavbou, nad PRD nebo myšlenkou | úpravy PRD, `decisions.md` (i zamítnuté námitky), otevřené otázky s testem v `todo.md` |
| [`/codex-review`](plugins/workshop/skills/codex-review/) | před merge větve nebo PR | opravy na větvi, `docs/review.md` se zamítnutými nálezy, odložené věci v `todo.md` |
| [`/knowledge`](plugins/workshop/skills/knowledge/) | když chcete zlepšit pokyny pro Clauda | nejvýš tři návrhy, změny dokumentace jen po výběru |
| [`/konec`](plugins/workshop/skills/konec/) | na konci každé session | předávku `## Kde jsme skončili` a aktualizaci důležitých rozhodnutí a záludností |
| [`/pokracuj`](plugins/workshop/skills/pokracuj/) | po `/clear` nebo druhý den | nic, jen ověří předávku a začne prvním krokem |

**Chcete zlepšit CLAUDE.md?** Začněte [nástroji Anthropicu](plugins/workshop/skills/knowledge/README.md#začněte-nástroji-anthropicu). Volitelný plugin `claude-md-management` nabízí skill `claude-md-improver` pro kontrolu existujících instrukcí a příkaz `/revise-claude-md` pro poučení z aktuální práce. Workshop ho sám neinstaluje.

`/knowledge` pomáhá rozhodnout, co z doporučení v konkrétním projektu změnit. Zkuste `/knowledge status` pro mapu pokynů, `init` pro první návrh, `audit` pro kontrolu nebo `simplify` pro zjednodušení. Při kolizi názvů použijte `/workshop:knowledge`.

## Kdy použít /knowledge a kdy stačí /konec

**Na konci běžné práce stačí `/konec`.** Zkontroluje každý váš požadavek a připraví předávku. `/knowledge` spusťte, když chcete rozhodnout, jak předejít konkrétní chybě nebo zlepšit pokyny. Oba příkazy používají [stejná pravidla pro výběr znalostí](plugins/workshop/references/knowledge-policy.md).

Příklad z kurzu. Claude podruhé upravil lekci ve špatné větvi. `/knowledge` pomůže vybrat, jestli opravit návod, nebo kontrolovat větev skriptem. Pokud už kontrola funguje, `/konec` nebude přidávat do `CLAUDE.md` další zákaz. Když jste vytvoření kontroly teprve dohodli, předá ji jako nedokončený úkol. Odmítnutý návrh ani odstraněnou duplicitu nevrací.

| Co chceme uchovat | Kde to najde příští session |
|---|---|
| Rozdělanou práci, první krok a otázky | `docs/todo.md` → `## Kde jsme skončili` a otevřené úkoly |
| Proč jsme zvolili určitou variantu | `docs/decisions.md` nebo stávající záznam rozhodnutí |
| Těžko odhalitelnou záludnost a řešení | `docs/gotchas.md` nebo příslušný návod |
| Pokyn jen pro část projektu | Místní instrukce nebo pravidlo s `paths` |
| Co Claude potřebuje téměř vždy | Krátký pokyn či odkaz ve společném vstupu do projektu |

**Původní soubory zůstávají.** Nic se nemusí převádět. Na malém projektu stačí stávající pokyny a jedno dohodnuté místo pro předávku. Pokud zatím žádné nemáte, `/konec` nabídne jeho založení. Při předání jen v chatu se po `/clear` k předávce nedostanete.

### Kdy vám workshop nabídne pomoc

| Odkud tip přijde | Příklad důvodu | Co můžete spustit |
|---|---|---|
| `/pruvodce` | Chybějí společné pokyny nebo není jasné, které se načítají | `/knowledge init` nebo `/knowledge status` |
| `/oponentura` | Přijaté rozhodnutí odporuje pokynům pro nasazení | `/knowledge audit nasazení` |
| `/codex-review` | Stejná chyba ve dvou review a stále chybí prevence | `/knowledge prázdný export` |
| `/konec` | Stejný postup se udržuje na několika místech | `/knowledge simplify nasazení` |
| `/pokracuj` | Ověření odloženého tipu nebo nových změn potvrdilo rozpor s návodem | `/knowledge audit README.md` |

Každý příkaz může nabídnout nejvýš jeden konkrétní tip na `/knowledge`. Při plném kontextu dá `/konec` přednost předávce a případný tip uloží na příště. `/pokracuj` ho před připomenutím ověří. Tip neblokuje první krok a audit spouštíte sami. Příkazy rozpoznají dřívější volbu z dostupné konverzace a souborů. Samostatnou historii doporučení nevedou.

### Jak třídíme nálezy při review

- **vada:** opravit,
- **k rozhodnutí:** zeptat se, po jedné,
- **námět:** nejvýš tři,
- **drobnost:** nehlásit.

## Běží samo

| Část | Co dělá |
|---|---|
| [statusline](plugins/workshop/statusline/) | model, adresář, větev, PR, zaplnění kontextu, cena podle API, limity předplatného |
| [hlídač kontextu](plugins/workshop/hooks/) | při plném kontextu navrhne `/konec` → `/clear` → `/pokracuj` |
| [připomenutí /knowledge](plugins/workshop/hooks/README.md#kdy-se-ozve-knowledge) | při vybraných úpravách nasazení nebo databáze jednou za session nabídne audit návodů |
| [uvítání](plugins/workshop/hooks/) | po instalaci představí balík, po aktualizaci řekne, co je nového |
| [bez-diffu](plugins/bez-diffu/) | místo diffu po každé úpravě jen řádek `soubor · +12 −3`, celý diff pod **ctrl+o** |

## Materiály

- [Rychlý start](karta/rychly-start.pdf): jedna strana A4, kdy a jak který příkaz použít.
- [Cvičení na tři minuty](plugins/workshop/skills/knowledge/README.md#cvičení-na-tři-minuty) – co po opravě uložit a kdy stačí test.
- [Jak funguje oponentura](karta/oponentura.html): průvodce pro začátečníky.

## Odinstalace

```sh
claude plugin uninstall workshop@claudecode-workshop
claude plugin uninstall bez-diffu@claudecode-workshop
claude plugin marketplace remove claudecode-workshop
```

Pak z `~/.claude/settings.json` odstraňte `statusLine` a smažte `~/.claude/workshop-balik/`.

## Autor a licence

Patrick Zandl. [MIT](LICENSE).
