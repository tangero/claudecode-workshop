# Hlídač kontextu

Model sám nevidí, jak plný má kontext. Plný kontext je přitom nejčastější důvod, proč začne Claude zapomínat dohody a kompaktace zahodí rozdělanou práci.

`hlidac-kontextu.py` je `UserPromptSubmit` hook a při každé vaší zprávě kontext změří:

- **od 60 %:** po dokončení kroku Claude jednou větou navrhne postup `/konec` → `/clear` → `/pokracuj`,
- **od 80 %:** Claude nezačne nové větší téma, dokončí rozdělané a `/konec` navrhne hned.

Na každém prahu se ozve jen jednou. Když kontext klesne (po kompaktaci), prahy se znovu odjistí.

Přesné zaplnění bere ze [statusline](../statusline/). Bez ní ho spočítá ze záznamu session a velikost okna odhadne na 200 000 tokenů. Pro modely s oknem 1M nastavte `KONEC_OKNO=1000000`, nebo použijte statusline. Prahy se mění proměnnou `KONEC_PRAHY` (např. `50,75`).

## Instalace

Je součástí pluginu `workshop`, viz [instalace v hlavním README](../../../README.md#instalace).

Plugin registruje i `uvitani.py`: po instalaci představí balík, po aktualizaci shrne novinky z [CHANGELOG](../CHANGELOG.md) a udržuje aktuální kopii statusline v `~/.claude/workshop-balik/`.

## Kdy se ozve /knowledge

Po úspěšném `Edit` nebo `Write` v hlavní konverzaci připomene [`knowledge.py`](knowledge.py) příkaz [`/knowledge audit`](../skills/knowledge/) při změně:

- konfigurace nasazení v `wrangler.toml`, `wrangler.json`, `wrangler.jsonc` nebo `vercel.json`,
- databázového schématu `schema.prisma` nebo souboru `.sql` ve složce `migrations/` či jejích podsložkách.

Hook rozpozná název souboru. I změna komentáře proto může vyvolat tip. Změny přes terminál, Git nebo externí editor neuvidí. Audit spouštíte sami, až máte práci hotovou.

Claude Code dostane krátkou zprávu pro uživatele (`systemMessage`). V `additionalContext` předá Claudovi obecné téma, aby další příkaz tip neopakoval. Cestu k souboru ani jeho obsah do zpráv nevkládá. Hook nevolá model, nečte soubory projektu a nic nikam neodesílá. V `~/.claude/stav-kontextu/` založí prázdnou značku `<session>.knowledge`, aby tip ukázal nejvýš jednou za session. Bez možnosti uložit značku zůstane potichu.

Chcete-li vypnout tento automatický hook, spusťte `WORKSHOP_KNOWLEDGE=0 claude`. Samotný skill můžete používat dál.
