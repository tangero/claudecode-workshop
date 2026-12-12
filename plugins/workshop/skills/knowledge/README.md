# /knowledge – co má smysl zachovat

Po opravě, která vás stála půl hodiny hledání, zkuste `/knowledge`. Claude navrhne, jak příště hledání ušetřit. Když už vše podstatné vysvětluje test, může skončit bez jediného zápisu.

| Kdy | Co napsat |
|---|---|
| Po opravě | `/knowledge` |
| Chci probrat jen jednu věc | `/knowledge proč první import selhal` |
| Vracím se k projektu | `/knowledge audit` |
| Změnilo se nasazení | `/knowledge audit README.md` |

Při kolizi názvů použijte `/workshop:knowledge`. Skill je součástí pluginu a funguje i v projektu bez Gitu, bez `docs/` a bez předchozího spuštění `/pruvodce`.

## Co dostanete

Nejvýš tři doporučení s podklady, důvodem a konkrétním návrhem. Dokumentaci Claude upraví až po vašem výběru. Test či automatizaci navrhne k samostatnému zpracování. Předání práce další session dál řeší [`/konec`](../konec/).

[Upozornění](../../hooks/README.md#kdy-se-ozve-knowledge) vám u vybraných změn příkaz připomene. Můžete ho ignorovat. Samotné spuštění je vždy na vás.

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
- [Anthropic](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-md-management/commands/revise-claude-md.md) ukazuje, jak před úpravou projít práci ze session a nabídnout stručnou změnu.
