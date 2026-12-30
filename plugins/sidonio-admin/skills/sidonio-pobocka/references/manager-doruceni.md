# Doručovací zóny, SMS šablony a mapa řidičů

## Doručovací zóny

Zóna určuje, kam pobočka rozváží, kolik rozvoz stojí a jaká je minimální hodnota objednávky. Podle zóny se cena rozvozu doplní zákazníkovi na webu i pokladní na kase.

| Sloupec | Význam |
|---------|--------|
| **Název** | Název zóny |
| **Cena za doručení** | Poplatek za rozvoz do zóny |
| **Minimální hodnota objednávky** | Nejnižší částka, od které lze do zóny objednat rozvoz |
| **Váha** | Priorita. Když adresa leží ve více zónách, použije se zóna s vyšší váhou |
| **Doručitelné** | Zda se do zóny rozváží |
| **Aktivní** | Vypnutá zóna se nepoužívá |

Zóna **„Mimo zónu"** slouží pro adresy, které neleží v žádné nakreslené zóně. Pokladní u nich zadává cenu rozvozu ručně.

### Úprava zóny

Kliknutím na řádek otevřete zónu.

Nahoře upravíte cenu, minimální objednávku, název, váhu, barvu a doručitelnost. Barva odlišuje zónu na mapě.

### Území zóny na mapě

Část **Souřadnice** obsahuje mapu s územím zóny.

| Nástroj | Popis |
|---------|-------|
| **Nakreslit zónu** | Klikáním do mapy vyznačíte hranici zóny |
| **Importovat souřadnice** | Vloží území ze seznamu souřadnic |
| **Ikona zaměřovače** v seznamu Zóny | Vycentruje mapu na zónu |
| **Ikona koše** v seznamu Zóny | Smaže nakreslené území |

Přepínač **Mapa / Satelitní** mění podklad mapy.

### Dostupnost zóny

V části **Dostupnost** lze rozvoz do zóny omezit jen na některé dny a hodiny. Tlačítkem **„Přidat položku"** přidáte den, časy otevření a zavření, případně zaškrtnete **Zavřeno**.

### Vypnutí zóny

Zónu dočasně vypnete tlačítkem archivace nahoře ve formuláři. O vypnutí a zapnutí zóny dostanou manažeři a majitel notifikaci.

Změna ceny, minimální objednávky nebo území se zákazníkům projeví hned.

## SMS šablony {#sms}

SMS šablony jsou texty, které řidič jedním klepnutím posílá zákazníkovi z mobilní aplikace.

Kliknutím na šablonu ji otevřete.

| Pole | Popis |
|------|-------|
| **Název** | Název tlačítka v aplikaci řidiče |
| **Typ** | Jedu k vám, Blížím se, Zpoždění, Nezastižen nebo Jiné |
| **Pořadí** | Pořadí v nabídce |
| **SMS šablona** | Text zprávy |
| **Náhled zprávy** | Jak bude zpráva vypadat |

Typ **Nezastižen** má zvláštní význam. Teprve po odeslání této SMS může řidič označit objednávku jako nedoručenou.

Které šablony pobočka řidičům nabízí, se nastavuje v Nastavení pobočky v záložce Doručení.

Stávající šablony jsou psané bez diakritiky. SMS s diakritikou má nižší limit znaků a delší text se rozdělí do více zpráv.

## Mapa řidičů {#mapa}

Mapa ukazuje polohu řidičů a rozvozové objednávky.

V záhlaví je počet řidičů online a počet objednávek. Barvy objednávek odpovídají jejich stavu: Nová, Přijatá / Vaří se, Doručuje se, Nedoručena a Dokončená. Přepínačem **„Dokončené"** zobrazíte i dokončené objednávky. Mapa se sama obnovuje, ručně ji obnovíte tlačítkem **„Obnovit"**.

Řidič je na mapě vidět, jen když má spuštěnou mobilní aplikaci s povoleným přístupem k poloze. Trasu konkrétního řidiče a pořadí jeho objednávek najdete také na obrazovce rozvozu.
