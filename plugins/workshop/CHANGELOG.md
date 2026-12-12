# Co je nového

Nejnovější verze je nahoře. Uvítací hook po aktualizaci ukáže první sekci.

## 2026-12-12

- `/knowledge` pomůže vybrat správnou instrukci po opravě. Režimy `status`, `init`, `audit` a `simplify` pokryjí orientaci, začátek, kontrolu a zjednodušení.
- Pro CLAUDE.md může nabídnout nástroje Anthropicu z volitelného pluginu `claude-md-management`. Pokud už výsledek máte, naváže na něj.
- `/knowledge audit` porovná návody s projektem. Po vybraných změnách nasazení či databáze vám ho balík připomene nejvýš jednou za session. Automatický hook vypnete pomocí `WORKSHOP_KNOWLEDGE=0`.
- `/konec` a `/knowledge` sdílejí pravidla pro ukládání znalostí. Soubory zůstávají na svém místě. Případný tip z předávky `/pokracuj` nejdřív ověří.

## 2026-11-02

- Balík je plugin z GitHubu a aktualizuje se sám.
- `/oponentura` na konci nabídne stránku pro tým (jen na přání).
- Statusline se aktualizuje spolu s pluginem.
- Jednotný postup na konci práce i při plném kontextu: `/konec` → `/clear` → `/pokracuj`, ve stejném okně.
