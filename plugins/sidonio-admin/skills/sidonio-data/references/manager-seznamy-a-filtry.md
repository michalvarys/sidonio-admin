# Seznamy: hledání, filtry a export

Sekce Objednávky, Prodejní relace, Faktury na kase a další se zobrazují jako seznam. I seznam umí data třídit, sčítat a seskupovat, takže na řadu otázek nepotřebujete pivot ani graf. Příklady na této stránce jsou ze sekce **Objednávky**, stejné ovládání ale platí ve všech seznamech.

## Hledání

Začněte psát do pole **Hledat**. Pod polem se nabídne, ve kterém údaji se má hledat.

Zvolte řádek šipkami a klávesou Enter, nebo na něj klikněte. Například „Vyhledávání Zákazník pro: …" najde objednávky daného zákazníka. Hledaný výraz se zobrazí jako štítek, křížkem ho zrušíte.

Více štítků lze kombinovat. Dva výrazy ve stejném poli znamenají „jeden nebo druhý", výrazy v různých polích musí platit oba.

## Řazení a součty

- **Kliknutím na název sloupce** seznam seřadíte, druhým kliknutím pořadí obrátíte.
- **Pod číselnými sloupci** je součet zobrazených řádků, například celková částka.
- **Vpravo nahoře** je počet záznamů a šipky na další stránku.

## Filtry

Šipkou vpravo ve vyhledávacím poli otevřete panel se třemi částmi: **Filtry**, **Seskupit podle** a **Oblíbené**.

V části **Filtry** jsou přednastavené filtry dané sekce. U objednávek například **Paid** (zaplacené) nebo **With Campaign** (objednávky z reklamní kampaně). Kliknutím filtr zapnete, dalším kliknutím vypnete.

### Vlastní filtr

**Přidat vlastní filtr** otevře editor, ve kterém si podmínku sestavíte sami.

1. Vyberte **pole**, například Celkem, Stav nebo Datum.
2. Vyberte **operátor**: je rovno, obsahuje, je nastaveno, je větší než a podobně.
3. Zadejte **hodnotu**.
4. Tlačítkem **New Rule** přidáte další podmínku.
5. Potvrďte tlačítkem **Přidat**.

Nahoře volíte, zda má platit **jakékoli** z pravidel, nebo **všechna** najednou.

## Seskupení

Seskupení složí řádky do skupin a u každé ukáže počet záznamů a součet.

1. Otevřete panel a v části **Seskupit podle** zvolte pole.
2. Pokud pole v nabídce není, vyberte ho v rozbalovacím seznamu **Přidat vlastní skupinu**.

Na snímku výše jsou objednávky seskupené podle **dne v týdnu**. U každého dne je v závorce počet objednávek a vpravo součet tržeb. Je vidět, které dny jsou nejsilnější.

Stejně lze seskupit podle **hodiny objednávky** a zjistit, kdy je na pobočce špička:

Kliknutím na skupinu ji rozbalíte a uvidíte jednotlivé objednávky. Seskupení lze vnořovat: zvolte nejdřív jedno pole a pak druhé.

### Užitečná seskupení objednávek

| Seskupit podle | Co zjistíte |
|----------------|-------------|
| **Den v týdnu** | Které dny jsou nejsilnější |
| **Hodina objednávky** | Kdy je špička a kdy je klid |
| **Stav** | Kolik objednávek je zaplacených, zrušených, nových |
| **Je objednávka s doručením** | Poměr rozvozu a osobního odběru |
| **Doručovací zóna** | Do kterých zón se nejvíc rozváží |
| **Month** | Počty a tržby po měsících |
| **Source** / **Campaign** / **Medium** | Odkud zákazníci přišli (reklamní kampaně) |

## Sloupce

Ikonou posuvníků vpravo v záhlaví tabulky zapnete nebo vypnete volitelné sloupce.

Nastavení sloupců si prohlížeč pamatuje.

## Výběr řádků a export

Zaškrtnutím políčka vlevo vyberete řádky. Políčko v záhlaví vybere všechny řádky na stránce. Nad seznamem se objeví počet vybraných záznamů a tlačítko **Akce**.

### Export do Excelu

1. Vyberte řádky. Pro export všeho zaškrtněte políčko v záhlaví a potvrďte výběr všech záznamů.
2. Klikněte na **Akce → Export**.
3. Vlevo v části **Dostupná pole** přidejte znaménkem **+** údaje, které chcete exportovat.
4. Vpravo v části **Pole k exportu** změňte přetažením pořadí sloupců, košem pole odeberete.
5. Zvolte formát **XLSX** nebo **CSV**.
6. Klikněte na **Export**.

V poli **Šablona** si lze sestavený výběr polí uložit a příště ho použít znovu.

Export objednávek obsahuje jména, telefony a adresy zákazníků. Soubor ukládejte a sdílejte jen tak, jak to dovolují pravidla ochrany osobních údajů.

## Oblíbené

Kombinaci filtrů a seskupení si uložíte v části **Oblíbené → Uložit aktuální filtr**. Postup a význam voleb **Výchozí filtr** a **Sdílený** je stejný jako u pivotu.

## Kdy použít co

| Potřebuji | Nástroj |
|-----------|---------|
| Najít konkrétní objednávku nebo zákazníka | Hledání v seznamu |
| Rychlý součet a počet podle jednoho hlediska | Seskupení v seznamu |
| Tabulku se dvěma hledisky, například pobočky × měsíce | Pivot |
| Vidět trend, sezónnost nebo podíly | Graf |
| Uzávěrku směny nebo dne | Statistiky a uzávěrka |
| Data pro účetní nebo vlastní zpracování | Export do Excelu |
