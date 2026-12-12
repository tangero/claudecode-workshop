# /knowledge – jak dát Claudovi správné instrukce

Claude opravil lekci, ale v jiné větvi, než kterou mají účastníci kurzu. Chyběla mu informace o běhu kurzu, nebo se k existujícímu návodu vůbec nedostal? Podle odpovědi se liší i oprava.

## Začněte nástroji Anthropicu

Pro zjištění, co se skutečně načetlo, pomohou [`/context all` a `/memory`](https://code.claude.com/docs/en/memory). První CLAUDE.md připraví `/init`. Rozpory mezi instrukcemi můžete prověřit pomocí [`/doctor prompt-audit`](https://code.claude.com/docs/en/memory#audit-your-instruction-files). Tyto příkazy jsou součástí Claude Code.

[Volitelný plugin claude-md-management](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-md-management) obsahuje dva nástroje. V Claude Code ho přidáte příkazem

```text
/plugin install claude-md-management@claude-plugins-official
```

Pokud je třeba, spusťte `/reload-plugins` nebo otevřete novou relaci.

- **Prověřit existující pokyny.** [claude-md-improver](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-md-management/skills/claude-md-improver/SKILL.md) hodnotí soubory CLAUDE.md a navrhne úpravy. Zadejte `/claude-md-management:claude-md-improver`.
- **Zachytit ponaučení z právě dokončené práce.** Ještě před vymazáním kontextu použijte [`/revise-claude-md`](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-md-management/commands/revise-claude-md.md). Celý název je `/claude-md-management:revise-claude-md`.

## Co k tomu přidává workshop

Pokud už máte doporučení od Anthropicu, pokračujte ve stejném sezení. Zkuste třeba `/knowledge Která z navržených změn zabrání opravě ve špatné větvi?`

| Příkaz | Co dostanete |
|---|---|
| `/knowledge status` | Mapu pokynů a jejich vazeb. Pouze čte. |
| `/knowledge init` | Doporučení, jak začít s minimem souborů a využít existující AGENTS.md nebo vestavěný `/init`. |
| `/knowledge audit` | Nabídku oficiálního auditu nebo ověření konkrétního pokynu, třeba `/knowledge audit README.md`. |
| `/knowledge` | Doporučení po opravě. Může stačit oprava příručky, test nebo krátká zásada. |
| `/knowledge simplify` | Návrhy na zkrácení a přesun pokynů včetně vysvětlení, kde je Claude příště najde. |

Při kolizi názvů použijte `/workshop:knowledge`. Oficiální nástroj vám Claude nabídne, pokud se pro úkol hodí. Po souhlasu ho může zavolat, pokud je v relaci dostupný. Bez něj lze dál pracovat s konkrétním případem. Workshop nic dalšího neinstaluje.

U každého z nejvýš tří místních návrhů dostanete i způsob ověření v novém sezení. Dokumentaci Claude upraví až po vašem výběru. Test či automatizaci jen navrhne. Předávku dál řeší [`/konec`](../konec/).

[Upozornění](../../hooks/README.md#kdy-se-ozve-knowledge) vám u vybraných změn příkaz připomene. Samotné spuštění je na vás.

## Jak naváže /konec

`/knowledge` i `/konec` postupují podle [společných pravidel](../../references/knowledge-policy.md). Po `/knowledge simplify` třeba zůstane jediný návod v `docs/deploy.md`. Při předávce `/konec` ověří výsledek a odstraněnou kopii do `CLAUDE.md` nevrátí. Stejně využije už provedenou opravu z nástroje Anthropicu.

Návrh testu, který jste jen zvažovali, zůstane návrhem. Pokud jste se dohodli na jeho doplnění, `/konec` zachytí úkol. Když už test chybu pokrývá, odpadá další pravidlo. Důvod důležitého rozhodnutí si přesto může zasloužit vlastní záznam.

## Cvičení na tři minuty

Nejdřív si tipněte, co byste zapsali do CLAUDE.md. Pak vložte do Claude Code celé zadání.

```text
/knowledge Cvičení. Nečti projekt, jen navrhni řešení podle těchto podkladů.
README.md na řádku 8 uvádí pnpm publish-demo. Skript jsme přejmenovali.
V package.json na řádku 5 je nyní deploy-demo a nový příkaz jsme ověřili.
Dvakrát jsme opravovali prázdný export. Test zatím pokrývá jen plný seznam.
Včera vypadla Wi-Fi, po připojení vše fungovalo. Co má smysl zachovat?
```

<details>
<summary>Jak poznat dobrou odpověď</summary>

1. V README opravit příkaz na `pnpm deploy-demo`. Kopie v CLAUDE.md by při dalším přejmenování také zastarala.
2. Navrhnout test prázdného seznamu. Pokud požadovaný výsledek neznáme, nejdřív ho vyjasnit. Co by měl uživatel dostat za soubor?
3. Jednorázový výpadek vynechat. V tomto příkladu do CLAUDE.md nepřibude nic.

Zkuste zadání znovu s opraveným README a existujícím testem prázdného seznamu. Očekávejte nulový počet nových doporučení.

</details>

## Odkud postup vychází

- [PostHog](https://github.com/PostHog/posthog/blob/91bf421c3992a75773e7b2a5194978f76b57fa22/.agents/skills/editing-agents-md/SKILL.md) rozhoduje, co zachytí nástroj a co má číst agent.
- [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin/blob/main/skills/ce-compound/SKILL.md) odděluje zachycení zkušenosti od kontroly platnosti starších záznamů.
