# Co nastavuje pobočka

Zákaznická aplikace nemá vlastní administraci. Vše se řídí ze Sidonio administrace a z pokladny. Tabulka říká, kde hledat, když je potřeba něco na webu změnit.

| Chci změnit na webu | Kde to udělám |
|---------------------|---------------|
| Pobočka ukazuje Zavřeno, otevírací dobu | Otevírací doba |
| Mimořádně zavřeno, jiné hodiny, pauza v objednávkách | Výjimky otvírací doby |
| Okamžitě zastavit příjem objednávek nebo rozvoz | Pokladna → Nastavení relace |
| Čas, který zákazník vidí jako dobu přípravy a doručení | Nastavení relace, výchozí v Nastavení pobočky → Doručení |
| Kam se rozváží, cena dopravy, minimální objednávka | Doručovací zóny |
| Platební metody na webu | Nastavení pobočky → Platby web |
| Produkt došel, přídavek není | Kuchyň → Dostupnost produktů a surovin |
| Nový produkt, cena, popis, fotka, alergeny, volby | Produkty v Odoo (majitel) |
| Kategorie viditelná jen v určité hodiny | Časová dostupnost kategorie v Odoo |
| Bannery na úvodní stránce | Propagační bannery |
| Novinky a vyskakovací oznámení | Novinky pobočky |
| Sazba věrnostních bodů, bonusy | Nastavení pobočky → Zákazníci |
| Slevové kódy a akce 2+1 | Promo programy v Odoo (majitel) |
| Push kampaň zákazníkům | Notifikace zákazníkům |
| Odpověď na dotaz zákazníka | Interní chat v administraci |
| Název, adresa, telefon, fotka pobočky, adresa webu pobočky | Nastavení pobočky v Odoo (majitel) |

## Co vidí pobočka z webových objednávek

- Nová objednávka přijde na pokladnu jako fialová karta a pípne. Pokladní ji **přijme** a zvolí čas, viz Seznam objednávek.
- Ve statistikách je u objednávky vidět, odkud zákazník přišel (reklamní kampaň), viz Seznamy a filtry.
- Objednávky bez registrace jsou označené jako **neověřené**, dokud zákazník neprojde ověřením, viz štítek NEOVĚŘENO v seznamu objednávek.
