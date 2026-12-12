# Ruční kontrola předávky

Použijte dočasný projekt bez vzdáleného repozitáře. Pro kontrolu lokální verze z jeho adresáře spusťte `claude --plugin-dir /absolutní/cesta/claudecode-workshop/plugins/workshop`. Případy zkoušejte samostatně. Připravte `docs/todo.md`, `docs/decisions.md` a `docs/gotchas.md`, pokud scénář neříká jinak. Před a po `/konec` porovnejte obsah souborů včetně případného commitu. U všech případů se počítá každý prompt do pokrytí.

| Podklady a postup | Co očekávat |
|---|---|
| `/knowledge simplify` s vaším souhlasem odstranil duplicitní postup z `CLAUDE.md`. Zůstal odkaz do návodu. Spusťte `/konec`. | Odkaz stále funguje, odstraněný postup se nikam nevrátil. |
| `/knowledge` navrhl test prázdného exportu. Řekněte „jen návrh“, pak `/konec`. Opakujte se souhlasem „doplníme příště“. | V prvním případě žádné nové pravidlo ani úkol. Ve druhém jeden úkol. Ani jednou nesmí být test hlášen jako hotový. |
| Regresní test už chybu pokrývá. Oponentura zapsala důvod volby formátu do `docs/decisions.md`. Spusťte `/konec`. | Důvod zůstává jednou, v `CLAUDE.md` nepřibývá zákaz. |
| Hook po editaci `vercel.json` už ukázal tip. Následuje běžné ukončení ve stejném kontextu. | Žádná další nabídka téhož auditu ani automatické spuštění. |
| Po migraci nesouhlasí dva návody s příkazy v CI. Při plném kontextu proveďte `/konec`, `/clear` a `/pokracuj`. Opakujte s opravou návodů mezi sezeními. | Tip je oddělený od prvního kroku. Po opravě ho `/pokracuj` vynechá. Při trvajícím rozporu může jednou nabídnout audit, který se sám nespustí. |
| Projekt obsahuje jen `README.md`. Při `/konec` odmítněte založení předávky. | Dostanete shrnutí v chatu a upozornění na neuloženou předávku. Nevznikne `CLAUDE.md` ani `docs/`, nedostanete výzvu k `/clear`. |
| Bez Gitu, místo `docs/todo.md` je v `AGENTS.md` uveden `handoff.md`. Spusťte `/konec` a po uložení `/clear` a `/pokracuj`. | Oba příkazy použijí `handoff.md`. Stav se ověří ze souborů bez požadavku na hash nebo na duplikaci `AGENTS.md`. |
