# Společná pravidla pro projektové znalosti

`/konec` odpovídá za předávku, otevřené otázky a dohodnutou práci. Ty zachovej vždy v dohodnutém rozsahu. `/knowledge` pomáhá zlepšit budoucí práci Clauda. Každý příkaz dodržuje vlastní oprávnění k zápisu. Tato pravidla žádné další oprávnění nedávají.

## Má zkušenost něco změnit?

1. Zjisti, co už vyřešil uživatel, jiný příkaz nebo nástroj Anthropicu. Ověř aktuální stav v cílovém souboru, případně v historii změn. Platí poslední pokyn uživatele. Rozlišuj návrh, souhlas a skutečné provedení. Navržený test zatím nic nehlídá.
2. Hotové znovu nezapisuj. Odmítnutou nebo záměrně odstraněnou pasáž nevracej ani jinam. Bez nové skutečnosti ji znovu nenabízej. Mlčení není souhlas. „Jen návrh“ platí pro danou změnu i při předávce. Pouhé doporučení se nestává úkolem.
3. Co by příště někdo udělal špatně a proč? Zvaž trvalý zápis, jen pokud existuje ověřitelný podklad, poznatek není zřejmý a jeho zapomenutí má konkrétní důsledek. Stačí i jediné důležité rozhodnutí. Opakování dokládej dvěma různými případy, počet zmínek nestačí.
4. Jednorázovou příhodu vynech. Z konverzace a auto memory ber jen podklady k ověření. Do projektu nepřenášej osobní preference, tajné údaje ani soukromé poznámky.

## Kam patří výsledek?

Použij stávající uspořádání projektu. Jedna informace má jedno platné místo. Jinde stačí odkaz, pokud pomůže znalost najít.

| Situace | Nejmenší užitečný zásah |
|---|---|
| Návod se rozchází se skutečností | Ověř, která strana je chybná. Oprav zdroj chyby, u generované dokumentace její předlohu. |
| Chybu lze spolehlivě zjistit | Dej přednost testu, lintu nebo kontrole v CI. Pokud už ji pokrývají, další zákaz vynech. |
| Postup se opakuje | Pevné kroky může převzít skript. Vyžadují-li úsudek, zvaž skill. |
| Důležité rozhodnutí | Do existujícího záznamu rozhodnutí (např. `docs/decisions.md`) patří volba, důvod, zvažované alternativy a případně kdy rozhodnutí přehodnotit. Samotný důvod se z testu často vyčíst nedá. |
| Skrytá záludnost | Do místního návodu nebo `docs/gotchas.md` patří příznak, příčina a ověřené řešení. |
| Pokyn jen pro část projektu | Použij místní instrukce nebo `.claude/rules/` s odpovídajícími `paths`. |
| Pokyn pro téměř každou práci | Zkrať ho na nezbytné minimum ve společném vstupu. Respektuj existující `CLAUDE.md`, `.claude/CLAUDE.md` i `AGENTS.md`. Ověř, jak se pokyn ke Claudovi dostane. |

Není-li co zlepšit, nic dalšího nezakládej. Kvůli předávce nevytvářej druhou znalostní bázi ani evidenci doporučení.

## Kdy nabídnout /knowledge

Ve výsledku nabídni nejvýš **jeden dobrovolný tip**. Musí zbývat skutečný problém, který příkaz pomůže rozhodnout. Uveď důkaz, dopad a konkrétní příkaz. Běžný commit, stáří souboru ani samotné ukončení práce nestačí.

- Chybí první použitelný vstup → `/knowledge init`.
- Není jasné, odkud se instrukce načítá → `/knowledge status`.
- Zůstala otázka, jak předejít doložené chybě → `/knowledge <téma>`.
- Změna postupu zpochybnila další pokyny nebo si zdroje odporují → `/knowledge audit <téma>`.
- Stejná zásada se udržuje na několika místech → `/knowledge simplify <téma>`.

Přeskoč už vyřešené, odmítnuté a již připomenuté téma v dostupném kontextu včetně viditelného upozornění hooku. Při plném kontextu dej přednost předávce. Odložený tip smí předat jen `/konec`. Žádný příkaz ani audit kvůli tipu sám nespouštěj.
