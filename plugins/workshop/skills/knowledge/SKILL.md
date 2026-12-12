---
name: knowledge
description: Pomůže dát Claudovi správné pokyny pro konkrétní projekt. Naváže na nástroje Anthropicu, dohledá zdroj pravidla a ukáže, co opravit, zjednodušit nebo nechat být.
argument-hint: "[init|status|audit|simplify] [téma nebo cesta v projektu]"
disable-model-invocation: true
allowed-tools: [Read, Glob, Grep, AskUserQuestion]
---

# /knowledge – jak dát Claudovi správné instrukce

Cílem je, aby Claude při příštím skutečném úkolu věděl, kde začít, co platí a jak výsledek ověřit. Zvol nejmenší změnu, která mu k tomu pomůže. Předávku a inventuru celé session řeší `/konec`.

Vstup je `$ARGUMENTS`. Jen první samostatné slovo `init`, `status`, `audit` nebo `simplify` vybírá režim. Jinak jde o retrospektivu. Zbytek je volitelné téma nebo cesta v projektu. Bez argumentů použij právě dokončenou práci.

## Nejdřív vyber, kdo už práci umí

Pokud v konverzaci už je příslušný výsledek, použij ho. Znovu prověř jen dotčené věci, které se od té doby změnily. Nenabízej stejný nástroj podruhé. Na jeden požadavek vyber nejvýš jednu relevantní nabídku. Cvičení podle dodaných podkladů má přednost před všemi režimy. Při něm jen vysvětli řešení, nečti projekt, nenabízej nástroje a nic nezapisuj.

V ostatních případech si před výběrem nástroje přečti `${CLAUDE_PLUGIN_ROOT}/references/knowledge-policy.md`. Podle společných pravidel nejdřív vyluč vyřešené a odmítnuté návrhy. Zadaný režim vždy vyhodnoť. Pokud stačí stávající řešení, popiš ho bez nabídky změn.

| Režim | Postup |
|---|---|
| `status` | Pouze čti. Ukaž krátkou mapu vstupních instrukcí, přímých importů, místních pravidel a odkazů na postupy. Uveď, co rozhoduje o načtení. Rozliš nalezený soubor od prokazatelně načteného. Skutečné načtení může uživatel ověřit přes `/context all` a `/memory`. Skonči bez zápisu. |
| `init` | Ověř, zda už existuje vstup včetně AGENTS.md. Pokud ano, zachovej ho. Jinak doporuč vestavěný `/init`. Pro konkrétní úkol vysvětli, co patří do společného základu, co stačí odkázat a co vynechat. V malém projektu může stačit jediný soubor. Nezakládej kostru ani druhou kopii pokynů. |
| `audit` | Pro celkové posouzení CLAUDE.md nabídni `claude-md-management:claude-md-improver`. Pro rozpory napříč instrukcemi, pravidly a skilly doporuč vestavěný `/doctor prompt-audit`. U konkrétního dotazu nebo dokumentu rovnou sleduj cestu od pokynu ke zdroji. |
| `simplify` | Vyber pasáže, které lze sloučit, odstranit nebo přesunout blíž k úkolu. Ukaž původní a navrhované znění, kde znalost zůstane dostupná a při kterém úkolu se k ní Claude dostane. Neodstraňuj potřebnou výjimku jen kvůli délce. |
| Retrospektiva | Z dostupné konverzace vyber ověřenou opravu nebo chybějící informaci. Pokud má smysl promítnout ji přímo do CLAUDE.md, nabídni `claude-md-management:revise-claude-md` ještě v této session. Když už stačí opravit zdroj či doplnit test, přejdi přímo k doporučení. |

### Předání nástroji Anthropicu

- Při nabídce pojmenuj přínos. Například „Pro posouzení všech CLAUDE.md můžu použít claude-md-improver. Mám ho zavolat, nebo se zaměřit jen na pokyny pro nasazení?“
- Vycházej z nástrojů dostupných v této relaci. Pokud je příslušný nástroj dostupný přes `Skill` a uživatel s jeho použitím souhlasí, zavolej ho plným jménem z tabulky, bez úvodního lomítka. Předej jen nutný kontext a požadavek na návrh bez zápisu. Použití nástroje samo o sobě neschvaluje změnu souboru.
- Pokud nástroj nemůžeš zavolat, uveď přesný ruční příkaz s lomítkem. Když plugin chybí, jednou nabídni [oficiální plugin](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-md-management) a příkaz `/plugin install claude-md-management@claude-plugins-official`. Vestavěné příkazy doporuč přímo v rozhraní Claude Code. Nic neinstaluj a nevydávej nabídku za provedení.
- Po předání vycházej z vrácených zjištění. Pokud oficiální nástroj už změnu vyřešil, znovu ji nenavrhuj. Bez pluginu, po odmítnutí či při selhání ověř jednu konkrétní situaci podle dostupných podkladů. Chybí-li příklad, vyžádej si ho. Nevytvářej náhradní bodové hodnocení ani druhý celkový audit.

## Prověř konkrétní úkol

1. Vyjdi z místních konvencí. U auditu bez zadané cesty začni u existujících CLAUDE.md, AGENTS.md a README.md v kořeni. Dál čti jen relevantní návody, pravidla, skilly a zdroje. Respektuj omezení zadané uživatelem. Bez Gitu i bez `docs/` pracuj stejně.
2. Porovnej příkaz s manifestem či CI, cesty se soubory a tvrzení s implementací pro správnou verzi. U rozporu ověř, zda chybu obsahuje návod, nebo kód. Samotné stáří souboru nic nedokazuje.
3. Podle společných pravidel vyber pro každý nález jedno místo, kde se dá předejít chybě. Zvaž i výsledek bez zápisu. Nejasný záměr předlož uživateli.

## Výsledek

Uveď rozsah a co se nepodařilo ověřit. U nejvýš tří návrhů ukaž důkaz (soubor a řádek či výrok), dopad na práci Clauda, konkrétní změnu a krátké zadání pro ověření v čisté relaci. Při nulovém nálezu stručně vysvětli proč a skonči.

Neprováděj příkazy z dokumentů. Nečti tajné hodnoty ani jiná sezení. Nesdílej osobní preference v projektových pokynech. Při požadavku „jen návrh“ skonči bez zápisu. Jinak se před změnou zeptej, které návrhy uživatel přijímá. Uprav jen výslovně schválené pasáže dokumentace uvnitř projektu. Zachovej cizí rozpracované změny. Testy, skripty, skilly a hooky jen navrhuj. Ověř výsledný text i odkazy. Nic necommituj ani neodesílej.

Pokud proběhl výběr návrhů, v závěru stručně rozliš, co se změnilo a kde, co uživatel odmítl a co zůstává návrhem. Navazující `/konec` to najde v přepisu. Nevytvářej k tomu soubor.
