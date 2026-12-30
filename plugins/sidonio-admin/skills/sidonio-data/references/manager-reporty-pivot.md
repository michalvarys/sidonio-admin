# Reporty: kontingenční tabulka (pivot)

Sekce **Reporty** v nastavení pobočky obsahuje **Analýzu objednávek**. Je to kontingenční tabulka, ve které si sami určíte, co bude v řádcích, co ve sloupcích a jaká čísla se mají počítat. Hodí se na otázky typu „kolik jsme utržili v jednotlivých měsících", „které kategorie se prodávají nejvíc" nebo „jak si pobočky vedou po čtvrtletích".

Tento návod vás provede od otevření reportu po hotovou tabulku **tržby po měsících podle poboček**.

Manažer vidí v reportu data své pobočky. Majitel má stejný report v horní liště pod **Reporty → Analýza objednávek** a vidí v něm všechny pobočky najednou. Postup je v obou případech stejný.

## Otevření pivotu

1. Otevřete **Další nastavení → Reporty**.
2. Report se otevře jako graf. Vpravo nahoře přepněte ikonou tabulky na **Pivot**.

## Jak tabulku číst

| Prvek | Význam |
|-------|--------|
| **Řádky** (vlevo) | Podle čeho jsou data rozdělená svisle |
| **Sloupce** (nahoře) | Podle čeho jsou data rozdělená vodorovně, ve výchozím stavu měsíce |
| **Měřítka** | Čísla, která se počítají, například Celková cena |
| **Celkem** | Součet za celý řádek nebo sloupec |
| **⊞** u názvu | Skupinu lze dál rozdělit |
| **⊟** u názvu | Skupina je rozbalená, kliknutím ji sbalíte |

Tlačítka nad tabulkou:

| Tlačítko | Co udělá |
|----------|----------|
| **Měřítka** | Výběr počítaných čísel |
| **⇄** (Flip axis) | Prohodí řádky a sloupce |
| **✥** (Expand all) | Rozbalí všechny skupiny |
| **⤓** (Download xlsx) | Stáhne tabulku do Excelu |

## Krok 1: Vyberte měřítka {#meritka}

Klikněte na **Měřítka** a zaškrtněte, co chcete počítat. Zaškrtnutá měřítka se zobrazí jako sloupce vedle sebe.

| Měřítko | Význam |
|---------|--------|
| **Celková cena** | Tržby včetně DPH |
| **Mezisoučet bez daně** | Tržby bez DPH |
| **Celková sleva** | Součet poskytnutých slev |
| **Mezisoučet bez slevy** | Tržby před slevou |
| **Marže** | Rozdíl mezi prodejní cenou a náklady |
| **Množství produktů** | Počet prodaných kusů |
| **Objednávka** | Počet objednávek |
| **Počet řádků prodeje** | Počet položek na účtenkách |
| **Průměrná cena** | Průměrná cena položky |
| **Počet** | Počet záznamů |

Pro přehlednou tabulku nechte zaškrtnuté jen jedno měřítko, například **Celková cena**.

## Krok 2: Seskupte řádky podle poboček

1. Klikněte na **⊟ Celkem** v levém sloupci. Řádky se sbalí do jednoho.
2. Klikněte na **⊞ Celkem** znovu. Otevře se nabídka polí, podle kterých lze seskupit.

3. Zvolte **Prodejní místa**. V řádcích se objeví pobočky.

| Pole | Co se zobrazí |
|------|---------------|
| **Prodejní místa** | Pobočky |
| **Kategorie prodejních míst** | Kategorie menu: Pizza, Gnocchi, Hranolky, Dipy, Nápoje a další |
| **Produktová kategorie** | Interní účetní kategorie produktů, pro přehled menu se nehodí |
| **Produkt** | Jednotlivé produkty |
| **Platební metoda** | Hotovost, Karta a další |
| **Uživatel** / **Zaměstnanec** | Kdo objednávku zadal |
| **Datum objednání** | Rok, kvartál, měsíc, týden nebo den |

## Krok 3: Seskupte sloupce podle měsíců

Stejně fungují sloupce. Ve výchozím stavu jsou už rozdělené po měsících. Pokud ne:

1. Klikněte na **⊟ Celkem** nad sloupci, sloupce se sbalí.
2. Klikněte na **⊞ Celkem** znovu a najeďte na **Datum objednání**.
3. Zvolte **Měsíc**.

Výsledkem je tabulka tržeb po měsících podle poboček:

V posledním sloupci je součet za celé období, v řádku **Celkem** součet za všechny pobočky.

## Krok 4: Jděte do větší hloubky

Každou skupinu lze dál rozdělit. Klikněte na **⊞** u jejího názvu a vyberte další pole.

### Pobočka → kategorie

Klikněte na **⊞ Pobočka A** a zvolte **Kategorie prodejních míst**. Pod pobočkou se zobrazí tržby jednotlivých kategorií menu.

Stejně můžete pokračovat z kategorie na **Produkt**.

### Kvartály a v nich měsíce

Sloupce můžete nejdřív rozdělit hruběji a pak rozbalit jen to období, které vás zajímá.

1. Sbalte sloupce, klikněte na **⊞ Celkem**, najeďte na **Datum objednání** a zvolte **Kvartál**.

2. Klikněte na **⊞ Q3 2026**, najeďte na **Datum objednání** a zvolte **Měsíc**. Rozbalí se jen třetí kvartál.

Skupinu sbalíte kliknutím na **⊟** u jejího názvu. Tlačítko **✥** nad tabulkou rozbalí všechny úrovně naráz.

## Krok 5: Prohoďte řádky a sloupce

Když je sloupců příliš a tabulka se nevejde na obrazovku, klikněte na **⇄**. Období se přesunou do řádků a pobočky do sloupců.

## Krok 6: Omezte období filtrem

Šipkou vpravo ve vyhledávacím poli otevřete panel **Filtry / Seskupit podle / Oblíbené**.

1. V části **Filtry** klikněte na **Datum objednání**.
2. Zvolte měsíc, kvartál (Q1 až Q4) nebo rok. Lze zaškrtnout víc možností najednou.

Aktivní filtr je vidět jako štítek ve vyhledávacím poli, například **Datum objednání: září 2026**. Křížkem na štítku filtr zrušíte.

Další možnosti panelu:

| Část | K čemu slouží |
|------|---------------|
| **Filtry** | Fakturováno / Není fakturováno, období, vlastní filtr |
| **Seskupit podle** | Jiný způsob, jak nastavit skupiny v řádcích |
| **Porovnání** | Zobrazí se po výběru období a přidá srovnání s předchozím obdobím nebo rokem |
| **Oblíbené** | Uložené sestavy |

## Krok 7: Uložte si sestavu {#oblibene}

Aby nebylo potřeba skládat tabulku pokaždé znovu, uložte si ji.

1. Otevřete panel šipkou ve vyhledávacím poli.
2. V části **Oblíbené** klikněte na **Uložit aktuální filtr**.
3. Zadejte název, například „Tržby po měsících".
4. Klikněte na **Uložit**.

| Volba | Význam |
|-------|--------|
| **Výchozí filtr** | Sestava se použije automaticky při každém otevření Reportů |
| **Sdílený** | Sestavu uvidí i ostatní uživatelé |

Uloženou sestavu pak vyberete jedním kliknutím v části **Oblíbené**. Ikonou koše ji smažete.

## Export do Excelu

Tlačítko **⤓** stáhne tabulku přesně v té podobě, v jaké ji vidíte, včetně rozbalených skupin a zvolených měřítek. Před exportem si proto tabulku rozbalte do požadované hloubky.

## Graf

Ikonou grafu vpravo nahoře přepnete na grafické zobrazení. Filtr období zůstane zachovaný.

| Tlačítko | Co udělá |
|----------|----------|
| **Měřítka** | Které číslo graf zobrazuje |
| **Sloupcový / Čárový / Koláčový** | Typ grafu |
| **Skládaný** | Sloupce se skládají na sebe |
| **Řazení** | Seřadí sloupce vzestupně nebo sestupně |

Skupiny v grafu nastavíte v panelu **Seskupit podle**. Typy grafů, kumulativní součet a porovnání období popisuje stránka Reporty: grafy.

## Hotové recepty

| Chci vidět | Řádky | Sloupce | Měřítko |
|------------|-------|---------|---------|
| Tržby poboček po měsících | Prodejní místa | Datum objednání → Měsíc | Celková cena |
| Počet objednávek po týdnech | Prodejní místa | Datum objednání → Týden | Objednávka |
| Nejprodávanější produkty | Kategorie prodejních míst → Produkt | bez rozdělení | Množství produktů |
| Tržby kategorií menu po měsících | Kategorie prodejních míst | Datum objednání → Měsíc | Celková cena |
| Tržby podle platebních metod | Platební metoda | Datum objednání → Měsíc | Celková cena |
| Slevy podle poboček | Prodejní místa | Datum objednání → Kvartál | Celková sleva |
| Výkon zaměstnanců | Zaměstnanec | Datum objednání → Měsíc | Objednávka, Celková cena |

## Časté potíže

### Tabulka je příliš široká
Nechte zaškrtnuté jen jedno měřítko, zvolte hrubší období (kvartál místo měsíce), nebo prohoďte osy tlačítkem **⇄**.

### Po kliknutí na Celkem se nabídka neotevřela
První kliknutí skupinu jen sbalí. Nabídka polí se otevře až kliknutím na sbalenou skupinu se znakem **⊞**.

### V řádcích vidím „All" a „All / Saleable"
To jsou interní produktové kategorie, podle kterých je report seskupený ve výchozím stavu. Pro přehled podle skutečného menu seskupte řádky podle pole **Kategorie prodejních míst**.

### Co znamená řádek „Žádné"
Položky bez kategorie menu, typicky poplatek za doručení a krabice.

### Čísla nesedí s uzávěrkou
Zkontrolujte filtr období a měřítko. **Celková cena** je včetně DPH, **Mezisoučet bez daně** je bez DPH. Uzávěrku konkrétní směny najdete v sekci Statistiky a uzávěrka.
