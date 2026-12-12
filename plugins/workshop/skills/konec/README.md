# /konec – předávka směny

Připraví další session na konkrétní první krok. Funguje i samostatně bez předchozího spuštění [`/knowledge`](../knowledge/).

- Projde seznam promptů. Po kompaktaci přečte i přepis předchozí části session.
- Každý váš prompt odškrtne v evidenci a na konci řekne poměr („prompty 11/11“).
- Projde session podle **Rumsfeldovy matice**:
  - **známé známé:** rozhodnutí, pravidla, záludnosti → zachová jen užitečné změny a jejich důvody,
  - **známé neznámé:** otevřené otázky → zapíše je jako otevřené, ne jako tvrzení,
  - **neznámé známé:** co padlo a nikdo si toho nevšiml → dohledá to a probere s vámi,
  - **mylně známé:** co v souborech platilo a session to vyvrátila → opraví to podle zdroje,
  - **neznámé neznámé:** co skill neviděl → přizná to s počty.
- Sporné věci s vámi probere jednu po druhé, drobnosti neřeší.
- V Gitu commitne vlastní změny podle domluvy. Respektuje omezení zápisu i odeslání.

Poměr „prompty 11/11“ zahrnuje i případy, kdy stačil test, už existoval správný návod nebo jste návrh odmítli. [Společná pravidla](../../references/knowledge-policy.md) brání i návratu pokynů odstraněných při `/knowledge simplify`. Pokud zbývá důležitá otázka o kvalitě instrukcí, může `/konec` nabídnout jeden tip nebo ho při plném kontextu předat přes `Tip na příště`.

## Příklad struktury projektu

```
projekt/
├─ CLAUDE.md
├─ README.md
├─ .claude/settings.json
└─ docs/
   ├─ PRD.md, PLAN.md, todo.md, decisions.md, gotchas.md
   ├─ design.md, readers.md, inputs.md
   └─ … další pomocné soubory (vypsané v CLAUDE.md)
```

Používáte jiné názvy nebo jen `AGENTS.md`? Stávající strukturu můžete ponechat. Pro `## Kde jsme skončili` se používá `docs/todo.md` nebo jiné dohodnuté místo. Nový soubor vznikne jen se souhlasem. Předávku, která zůstane jen v chatu, po `/clear` další session neuvidí.

## Instalace

Je součástí pluginu `workshop`, viz [instalace v hlavním README](../../../../README.md#instalace).

Po uložení předávky použijte `/clear` a [`/pokracuj`](../pokracuj/).

Skript `scripts/prepis.py` jde pustit i samostatně, potřebuje jen Python 3:

```sh
python3 scripts/prepis.py prehled ~/.claude/projects/<slug>/<session-id>.jsonl
```
