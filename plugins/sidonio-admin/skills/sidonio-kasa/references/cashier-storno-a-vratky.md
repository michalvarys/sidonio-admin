# Storno a vratky

Co s objednávkou jde udělat, záleží na tom, v jakém je stavu a jestli jste pokladní, nebo manažer.

## Přehled

| Situace | Postup | Kdo |
|---------|--------|-----|
| Rozpracovaná objednávka, ještě nezaplacená | **Akce → Zrušit objednávku** | Kdokoli |
| Nová objednávka čekající na přijetí | Tlačítko **Zrušit** na kartě v seznamu objednávek | Kdokoli |
| Rozvoz, který se nepodařilo doručit | **Nedoručeno** na obrazovce rozvozu | Přiřazený řidič |
| Osobní odběr, který si zákazník nevyzvedl | **Nevyzvednuto** v seznamu objednávek | Pokladní |
| Omylem nebo špatně zaúčtovaná platba | **Zrušit platbu** | **Jen manažer** |
| Vrácení peněz za zaplacenou objednávku | **Refundace** | **Jen manažer** |

Manažerské funkce má ten, kdo je na pobočce veden jako manažer a je právě přihlášený na kase. Ostatní pokladní tlačítka pro storno platby a refundaci vůbec nevidí.

Na telefonu je postup trochu jiný, viz Pokladna na mobilu.

## Zrušení rozpracované objednávky

V nabídce **Akce** zvolte **„Zrušit objednávku"**. Pokud objednávka obsahuje položky, pokladna se zeptá, jestli ji opravdu chcete smazat. V dotazu je číslo objednávky (například **#2**) a její částka, abyste nesmazali jinou objednávku.

## Zrušení nové objednávky

V seznamu objednávek klikněte na fialové kartě na **„Zrušit"** a potvrďte dotaz „Opravdu chcete zrušit objednávku? Tato akce je nevratná."

Zrušení nejde vrátit. Zákazník uvidí objednávku jako zrušenou.

## Nedoručeno a nevyzvednuto

Objednávku, kterou se nepodařilo předat, označte jako **Nedoručeno** (rozvoz) nebo **Nevyzvednuto** (osobní odběr). Vždy je potřeba vybrat důvod. Krok je konečný.

Nezaplacená objednávka se tím zároveň zruší. Důvod se uloží do poznámek objednávky.

Postup najdete na stránkách Seznam objednávek a Obrazovka rozvozu.

## Manažerské funkce v tabulce Objednávky

Storno platby i refundace se dělají v tabulce objednávek:

1. V nabídce **☰** zvolte **„Objednávky"**.
2. Filtr vpravo nahoře přepněte z **„Všechny aktivní objednávky"** na **„Zaplaceno"**.
3. Klikněte na objednávku.

Manažer vidí vpravo navíc:

| Prvek | Popis |
|-------|-------|
| **Zrušit platbu** | Smaže platbu a vrátí objednávku k zaplacení |
| **Podrobnosti** | Otevře úplný záznam objednávky s možností úprav |
| **Numerická klávesnice** a **Refundace** | Vrácení peněz za vybrané položky |
| Nápověda **„Vyberte produkt(y) k refundaci a nastavte množství"** | Zobrazuje se nad položkami |

Pokladní bez manažerského oprávnění vidí jen položky objednávky a tlačítka **Faktura** a **Vytisknout účtenku**. Detail objednávky se jim otevře pouze pro čtení.

## Zrušení platby (manažer) {#zruseni-platby}

Použijte, když byla objednávka zaúčtovaná omylem nebo špatnou platební metodou, například kartou místo hotovosti. Objednávka sama zůstává, jen se znovu otevře k zaplacení.

### Hned po zaúčtování

Na obrazovce účtenky klikněte na červené tlačítko **„Zrušit platbu (manažer)"**.

### Později

1. Otevřete **☰ → Objednávky** a filtr **„Zaplaceno"**.
2. Vyberte objednávku.
3. Klikněte na **„Zrušit platbu"**.

### Potvrzení

Pokladna se zeptá: „Platba objednávky … bude smazána a objednávka se vrátí na obrazovku platby. Pokračovat?"

Potvrďte tlačítkem **„Ok"**. Platba se smaže a objednávka se otevře na platební obrazovce, kde ji zaplatíte správnou metodou.

Tlačítko **„Zrušit"** dialog zavře a platba zůstane beze změny.

### Kdy platbu zrušit nejde

| Hláška | Důvod |
|--------|-------|
| „Zrušit platbu může jen manažer pobočky." | Na kase není přihlášený manažer |
| „Platbu lze zrušit jen u zaplacené objednávky" | Objednávka není ve stavu zaplaceno |
| „K objednávce už existuje faktura — platbu nelze zrušit, použijte refundaci." | K objednávce byla vystavena faktura |
| „Relace pokladny už je uzavřená — použijte refundaci." | Objednávka je ze směny, která už byla uzavřená |

Každé zrušení platby se zapíše do poznámek objednávky včetně jména manažera a smazaných plateb.

## Refundace (manažer) {#refundace}

Refundace vrací zákazníkovi peníze za celou zaplacenou objednávku nebo za její část. Použijte ji také tam, kde už nejde zrušit platbu (uzavřená směna, vystavená faktura).

1. Otevřete **☰ → Objednávky** a filtr **„Zaplaceno"**.
2. Vyberte objednávku.
3. Klikněte na položku, kterou vracíte.
4. Na klávesnici zadejte vracené množství. U položky se objeví **„K refundaci"** s počtem kusů.
5. Postup opakujte pro další položky.
6. Klikněte na **„Refundace"**.

Pokladna vytvoří vratku se zápornou částkou a otevře ji k zaplacení. Vyberte platební metodu, kterou peníze vracíte, a vratku zaúčtujte.

Vratku, kterou jste vytvořili, vždy dokončete zaúčtováním. Pokud jste ji založili omylem, obraťte se na podporu a nemažte ji sami.

## Storna v uzávěrce

Zrušené objednávky se započítají do uzávěrky směny v řádcích **„Storno rozvoz"** a **„Storno odběr"**, včetně seznamu stornovaných objednávek.
