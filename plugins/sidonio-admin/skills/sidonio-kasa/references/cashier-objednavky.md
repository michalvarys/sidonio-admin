# Vytvoření objednávky

Tato stránka popisuje, jak v pokladně sestavit objednávku: přidat produkty, nastavit jejich varianty, upravit položku a doplnit poznámky. Na ni navazují stránky Zákazník a rozvoz a Platba a uložení objednávky.

## Hlavní obrazovka

- **Košík** (vlevo) — položky objednávky a celková cena
- **Tlačítka pod košíkem** — **Zákazník**, **Rozvoz**, **Obecná poznámka** a **Akce**
- **Kategorie** (nahoře) — Pizza, Pizza s plněným okrajem, Gnocchi, Hranolky, Dipy, Nápoje a další
- **Produkty** — mřížka produktů ve zvolené kategorii
- **Vyhledávání** — pole **„Vyhledat produkty..."** v horní liště

## Nová objednávka

Novou objednávku založíte zeleným tlačítkem **+** v horní liště. Vedle něj jsou záložky rozpracovaných objednávek.

Pokud je v horní liště vybraná záložka už uložené objednávky (například **#1**), přidávají se produkty do ní. Pro nového zákazníka vždy nejdřív klikněte na **+**.

## Číslo objednávky a stav košíku {#stav-kosiku}

Nad položkami košíku je vždy vidět, na které objednávce právě pracujete, a barevný pruh, který říká, zda jsou změny uložené.

| Co vidíte | Význam |
|-----------|--------|
| **Nová objednávka** a **šedý pruh** | Objednávka ještě nebyla uložena |
| **#číslo** (například #2) a **zelený pruh** | Objednávka je uložená a v košíku je totéž, co na serveru |
| **#číslo**, **červený pruh** a nápis **Neuložené změny** | Uloženou objednávku jste změnili, ale změny zatím nejsou uložené |

Číslo je denní pořadové číslo objednávky, stejné jako na kartách v seznamu objednávek, v kuchyni a u řidiče. Pod ním je menším písmem dlouhé číslo účtenky.

### Vrácení na uložený stav

Když je pruh červený, vedle nápisu **Neuložené změny** je tlačítko **Vrátit na uložené**. Po potvrzení dotazu **Zahodit změny** se košík vrátí do posledního uloženého stavu a pruh zezelená. Tlačítkem **Pokračovat v úpravách** dialog zavřete a změny zůstanou.

Otevřeli jste omylem jinou objednávku a přidali do ní pizzu, nebo jste si spletli položku a nechcete ji mazat po jedné. Změny se uloží až tlačítkem **Uložit změny** nebo **Zaúčtovat** na platební obrazovce.

## Přidání produktu

Klikněte na produkt. Pokud má produkt varianty, otevře se okno **„Výběr atributu"**.

| Sekce | Co se volí |
|-------|-----------|
| **Typ pizzy** | Velikost, například M (26cm) nebo XL (40cm) |
| **Základ** | Rajčatový, smetanový, BBQ, špenátový, sýrový a další |
| **Vylepšení** | Přídavky, například Brokolice, Cheddar nebo Slanina |

U každé volby je vidět příplatek. Cena v záhlaví se přepočítává průběžně. Výběr potvrďte tlačítkem **„OK"**.

Přepínač **„Dostupnost na pobočce"** nahoře v okně zapíná a vypíná prodej produktu na vaší pobočce.

### Položka v košíku

V košíku je název produktu se zvolenými variantami, množství a cena. Krabice na pizzu se přidává automaticky podle velikosti jako samostatný šedý řádek.

Pod košíkem je numerická klávesnice s tlačítky **Množství**, **%** (sleva) a **Cena** pro úpravu vybrané položky.

## Úprava položky dvojklikem

Dvojklikem na položku v košíku znovu otevřete konfigurátor. Původní volby jsou předvybrané, takže stačí změnit velikost, základ nebo přídavky a potvrdit.

Cena, název položky i krabice se po potvrzení přepočítají.

| Situace | Co se stane |
|---------|-------------|
| Produkt nemá žádné varianty | Dvojklik neudělá nic |
| Objednávka je už zaúčtovaná | Hláška „Zaúčtovanou objednávku už nelze upravit" |
| Položka je vratka | Hláška „Položku vratky nelze upravit" |
| Položka je už v kuchyni | Varování „Položka už je v kuchyni" s volbami **„Přesto upravit"** a **„Zrušit"** |

Když upravíte položku, kterou už kuchyň připravuje, kuchař se o změně sám nedozví. Řekněte mu to.

## Poznámky

- **Obecná poznámka** — tlačítko pod košíkem, poznámka k celé objednávce
- **Poznámka k položce** — v nabídce **Akce**, poznámka k vybrané položce
- **Poznámka zákazníka** — v nabídce **Akce**

## Nabídka Akce

| Akce | Popis |
|------|-------|
| **Poznámka k položce** | Poznámka k vybrané položce v košíku |
| **Obnovit programy** | Znovu přepočítá slevy a věrnostní programy |
| **Platba s body** | Úhrada body z věrnostní peněženky zákazníka |
| **Zadejte kód** | Dárkový poukaz nebo slevový kód |
| **Odměna** | Výběr z dostupných odměn |
| **Poznámka zákazníka** | Poznámka, kterou uvidí zákazník |
| **Ceník** | Změna ceníku pro tuto objednávku (tlačítko nese název aktuálního ceníku) |
| **Zrušit objednávku** | Smaže rozpracovanou objednávku, viz Storno a vratky |

Platba body a odměny vyžadují přiřazeného zákazníka.

## Objednávka na cestě je zamčená {#na-ceste}

Jakmile si rozvozovou objednávku převezme řidič (stav **Doručuje se**), pokladna ji už nedovolí změnit. Řidič veze vytištěnou účtenku a vybírá její částku, takže každá změna by se rozešla s tím, co má řidič v ruce.

Při pokusu o změnu množství, ceny, přidání nebo odebrání položky, úpravu dvojklikem nebo změnu zákazníka a rozvozu se zobrazí hláška **„Objednávka je na cestě k zákazníkovi, už ji nelze upravit."** a nic se nezmění.

Zaplatit objednávku jde i nadále. Pokud je změna opravdu nutná, musí řidič objednávku nejdřív vrátit (odebrat přiřazení v aplikaci), nebo ji označit jako nedoručenou.

## Další krok

Objednávce přiřaďte zákazníka, případně rozvoz (Zákazník a rozvoz), a tlačítkem **„Pokračovat"** přejděte k platbě.
