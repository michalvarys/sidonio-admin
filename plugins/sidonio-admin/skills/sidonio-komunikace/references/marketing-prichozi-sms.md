# Příchozí SMS (Inbound SMS)

Když zákazník na marketingovou SMS odpoví, telefon brány odpověď přepošle do systému. Všechny odpovědi jsou v **SMS Gateway → Inbound SMS**.

| Sloupec | Význam |
|---------|--------|
| **Received** | Kdy SMS přišla |
| **From** | Číslo odesílatele |
| **Partner** | Zákazník dohledaný podle čísla |
| **Message** | Text odpovědi |
| **STOP** | Zpráva obsahuje STOP |
| **Blacklisted** | Číslo bylo přidáno na černou listinu |

## Odhlášení přes STOP

Do každé marketingové SMS se přidává „odhl. sms: STOP“ (volba **Add STOP message** v kampani i v plánovači). Když zákazník odpoví zprávou se slovem **STOP** (velikost písmen nehraje roli):

1. Číslo se přidá na **černou listinu** (Konfigurace → Telefonní čísla na blacklistu).
2. Zpráva se označí jako **STOP** a **Blacklisted**.
3. Zákazníka už žádný segment nevybere, takže mu nepřijde žádná další marketingová SMS.

Filtrem **STOP** ve vyhledávání zobrazíte jen odhlášení.

## Další odpovědi

Ostatní odpovědi (dotazy, poděkování, stížnosti) se zapíšou do karty zákazníka, pokud ho systém podle čísla najde. Projděte je pravidelně, zákazník často čeká na reakci.

Tlačítko **Reprocess** (po označení řádků) znovu dohledá zákazníky a zpracuje STOP. Použijte ho, když zákazník mezitím přibyl do systému.

## Zrušení odhlášení

Pokud se zákazník odhlásil omylem a sám chce SMS znovu dostávat, odeberte jeho číslo v **Konfigurace → Telefonní čísla na blacklistu**. Bez výslovného přání zákazníka to nedělejte.

*Jména a čísla zákazníků jsou na snímcích a ve videu anonymizovaná.*
