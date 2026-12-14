# REG01 - Regolamento sull’utilizzo degli strumenti aziendali

### Revisioni

| **Rev.** | **Data**   | **Descrizione** | **Redatto** | **Approvato** | **Classificazione** |
| -------- | ---------- | --------------- | ----------- | ------------- | --- |
| 0.0 | 23/11/2026 | Bozza per audit interno | RSGI | — | Interno |
| 1.0 | 30/11/2026 | Emissione | RSGI | CEO | Interno |

## 1 Scopo e destinatari

Il regolamento dice come si usano gli strumenti di lavoro di Vectorlab
per proteggere le informazioni dell'azienda e dei clienti. Vale per
dipendenti e collaboratori, compreso l'IT esterno, e per ogni
strumento usato per lavoro: portatili forniti da Vectorlab, account
aziendali, smartphone personali usati per la posta, macchine e
strumenti dei clienti.

È parte del pacchetto *[ALPR05.1.H](ALPR05.1.H%20-%20Documenti%20per%20il%20personale.md) - Documenti per il personale*:
ognuno ne conferma la lettura all'ingresso e ogni anno ([PR05.1](PR05.1%20-%20Gestione%20del%20personale.md)).

Per i dettagli tecnici si rimanda a [PR16.1](../A_ACCESSI/PR16.1%20-%20Gestione%20degli%20Accessi.md) (accessi), [PR32.1](../A_ASSET%20%26%20CONFIGURAZIONE/PR32.1%20-%20Gestione%20delle%20Configurazioni%20e%20dell%27Infrastruttura%20IT.md)
(crittografia), [PR27.1](../A_EVENTI%20%26%20INCIDENTI/PR27.1%20-%20Gestione%20Incidenti%20e%20Data%20Breach.md) (incidenti), [PR35.1](../8.2_PRODOTTI%20%26%20SERVIZI/PR35.1%20-%20Digital.md) (lavoro presso i clienti).

## 2 Account e credenziali

1. Per lavoro si usa solo l'account aziendale **@vectorlab-cg.com**,
   anche per accedere a ClickUp, GitHub e agli altri servizi. Non si
   usano caselle personali per lavoro.
2. La **verifica in due passaggi** è obbligatoria sull'account Google
   aziendale e, dove disponibile, su GitHub e sugli altri servizi.
3. Le credenziali di lavoro (anche quelle ricevute dai clienti) si
   custodiscono in **Bitwarden**. Non si scrivono su file, note o
   messaggi.
4. Password: lunghe (almeno 12 caratteri, meglio una frase), diverse
   per ogni servizio, mai riusate da account personali. Non serve
   cambiarle a scadenza fissa: si cambiano subito se c'è il sospetto
   che qualcuno le conosca.
5. Le credenziali sono personali: **non si condividono account**.
   L'unica eccezione sono gli account aziendali ad accesso unico di
   [PR16.1](../A_ACCESSI/PR16.1%20-%20Gestione%20degli%20Accessi.md) §5 regola 5 (servizi che danno all'azienda un solo account,
   es. acquisti, viaggi, utenze, pagamenti, social), usati da
   Amministrazione e CEO, con la password in Bitwarden condivisa solo tra
   loro. Ogni altro account
   usato da più persone va segnalato a RSGI, che lo gestisce come rischio
   fino alla sua eliminazione.

## 3 Portatili forniti da Vectorlab

Ogni persona lavora su un portatile fornito da Vectorlab e ne è
responsabile. Il portatile deve avere sempre:

1. **disco cifrato** (BitLocker o «Crittografia dispositivo» di
   Windows); la chiave di ripristino si salva nel Bitwarden aziendale,
   in una voce accessibile solo al System Administrator e
   all'Amministrazione, così l'azienda può recuperare i dati se serve;
2. **password o PIN** all'accesso; lo **schermo si blocca** ogni volta
   che ci si allontana dal portatile (Windows + L): è responsabilità di
   chi lo usa;
3. **aggiornamenti automatici** di Windows attivi;
4. **antivirus attivo** (Microsoft Defender è sufficiente).

**Controllo.** Ogni persona verifica da sola i 4 requisiti
all'assegnazione del portatile e poi una volta l'anno, e lo registra
nel proprio sottotask di presa visione (lista ClickUp «Consapevolezza e
formazione», [PR05.1](PR05.1%20-%20Gestione%20del%20personale.md)) indicando modello e numero di serie del portatile.
Questi sottotask formano l'inventario dei portatili. RSGI può
verificare a campione.

Regole d'uso:

- il portatile è personale: non si presta e non si usa con account
  condivisi;
- gli sviluppatori sono amministratori del proprio portatile perché
  devono installare strumenti di sviluppo; installano solo software da
  fonti ufficiali e con licenza valida ([ALPR05.1.G](ALPR05.1.G%20-%20Lista%20software%20permessi.md) - Lista software
  permessi), mai software pirata, e non disattivano i 4 requisiti;
- si blocca lo schermo (Windows + L) ogni volta che ci si allontana;
- il filtro web resta sempre attivo: Microsoft Defender SmartScreen di
  Windows e la protezione dai siti pericolosi del browser (es.
  «Navigazione sicura» di Chrome) non si disattivano;
- fuori sede il portatile non si lascia incustodito, né in auto in
  vista.

All'uscita dall'azienda il portatile si restituisce. Prima di
riassegnarlo o dismetterlo l'IT fa il ripristino di fabbrica con la
cancellazione completa del disco, e chi lo fa annota data e nome nel
modulo di riconsegna ([MDPR05.1.V](MDPR05.1.V%20-%20Modulo_consegna_riconsegna_HW_utenze.md), sezione G) ([PR05.1](PR05.1%20-%20Gestione%20del%20personale.md)). Lo stesso vale
per il cellulare aziendale.

### 3.1 Lavoro fuori sede

Queste regole valgono per chiunque lavori fuori dall'ufficio (casa, sede
del cliente, trasferta, lavoro agile secondo [ALPR05.1.E](ALPR05.1.E%20-%20Accordo%20Lavoro%20Agile.md)):

- si lavora solo con il portatile fornito da Vectorlab e con l'account
  aziendale;
- si usano reti protette da password; si evitano le reti Wi-Fi pubbliche
  aperte (in alternativa, l'hotspot del proprio telefono);
- il portatile non si lascia incustodito, né in auto in vista;
- in treno o in luoghi pubblici si evita che altri vedano lo schermo o
  ascoltino chiamate con informazioni dei clienti;
- perdita o furto del portatile, o un sospetto accesso al proprio
  account, si segnalano subito a sicurezza@vectorlab-cg.com (§8).

## 4 Smartphone personali

È possibile usare il proprio smartphone per posta, calendario e
ClickUp aziendali se ha:

- blocco con PIN, password o biometria;
- sistema operativo aggiornato;
- app solo dagli store ufficiali.

Non si salvano sul telefono allegati con dati dei clienti o dati
personali. In caso di perdita o furto si segnala subito (§8): l'IT
disconnette l'account aziendale dal telefono dalla console di Google.

## 5 Strumenti ammessi

| Uso | Strumento |
| --- | --- |
| Posta, calendario, documenti, videochiamate | Google Workspace (account aziendale) |
| Codice | GitHub, organizzazione Vectorlab; o repository del cliente |
| Attività, commesse, non conformità | ClickUp |
| Credenziali | Bitwarden |
| Intelligenza artificiale | Solo gli strumenti autorizzati in [PR35.1](../8.2_PRODOTTI%20%26%20SERVIZI/PR35.1%20-%20Digital.md) §2.3 |

Un nuovo servizio che tratta informazioni aziendali o dei clienti si
attiva solo con l'accordo del CTO, che lo fa registrare
nell'inventario degli asset e, se serve, tra i fornitori ([PR26.1](../A_FORNITORI/PR26.1%20-%20Gestione%20dei%20fornitori.md)).

**Messaggistica.** Le decisioni e i passaggi di lavoro (per esempio
«ho acquistato il certificato, va installato») si registrano in un
task ClickUp o per mail, non in chat. Per i messaggi rapidi tra
colleghi si usa Discord (decisione dell'Amministratore Unico del
18/11/2026, rischio accettato). Su Discord non si scrivono dati
personali, dati o codice dei clienti, password o altre credenziali:
per questi si usano ClickUp, la posta aziendale e Bitwarden. Non si
usano altre app di messaggistica per il lavoro.

## 6 Posta elettronica

- La casella aziendale si usa per lavoro; l'uso personale è
  occasionale.
- Prima di inviare si controllano i destinatari. Una mail ricevuta per
  errore si segnala al mittente e si cancella.
- Documenti con dati personali o informazioni riservate si
  condividono con un link Drive con accesso limitato alle persone
  necessarie, non come allegato aperto.
- Mail sospette (link o allegati inattesi, richieste urgenti di
  pagamenti o credenziali): non si aprono, si inoltrano a
  sicurezza@vectorlab-cg.com.
- Assenze programmate: risposta automatica con data di rientro e un
  contatto alternativo.
- Firma: nome, ruolo, Vector Lab S.r.l., sito.

## 7 Dati dell'azienda e dei clienti

1. Le informazioni aziendali si salvano su Google Drive o GitHub
   dell'organizzazione, non solo sul portatile. Copie locali solo per
   il tempo necessario. Almeno a fine giornata il codice si manda su
   GitHub (commit e push), anche se il lavoro non è finito ([PO25](../A_PROGETTAZIONE%20%26%20SVILUPPO%20SICURO/PO25%20-%20Sviluppo%20Sicuro.md) §4.2).
2. Per dati e codice dei clienti valgono prima di tutto le regole del
   cliente (offerta, NDA, istruzioni): se il cliente vieta di portarli
   fuori dai suoi strumenti, si lavora solo lì ([PR35.1](../8.2_PRODOTTI%20%26%20SERVIZI/PR35.1%20-%20Digital.md) §2.3).
3. Sulle macchine e sugli strumenti del cliente si seguono le regole
   del cliente.
4. Mai dati personali o codice dei clienti in strumenti di IA non
   autorizzati o in account personali.
5. La condivisione dei file su Drive va tenuta aggiornata: si tolgono
   gli accessi quando non servono più.
6. A fine commessa si cancellano copie locali, ambienti e demo con
   dati del cliente, salvo diverso accordo ([PR35.1](../8.2_PRODOTTI%20%26%20SERVIZI/PR35.1%20-%20Digital.md) §2.5).
7. Chiavette USB e dischi esterni: oggi Vectorlab non li usa. Se
   servono, si usano solo per lavoro e senza dati dei clienti, a meno
   che non siano cifrati. Per scambiare i file si preferisce Google
   Drive.

## 8 Incidenti, perdita o furto

Si segnala **subito** a **sicurezza@vectorlab-cg.com** (per le urgenze
si telefona all'IT esterno o al CISO):

- perdita o furto di portatile o smartphone;
- credenziali esposte o sospetto accesso al proprio account;
- mail sospetta aperta, comportamento anomalo del PC;
- dati inviati alla persona sbagliata.

In caso di furto si fa anche denuncia e se ne invia copia al CISO. Si
cambiano subito le password dei servizi usati da quel dispositivo. La
gestione segue [PR27.1](../A_EVENTI%20%26%20INCIDENTI/PR27.1%20-%20Gestione%20Incidenti%20e%20Data%20Breach.md).

Le domande e le richieste sui dati personali (proprie, dei clienti o di
altre persone) si inviano a **privacy@vectorlab-cg.com**, gestita dal
Referente Privacy ([PR31.1](../A_CONFORMITA_/PR31.1%20-%20Gestione%20dei%20Diritti%20degli%20Interessati.md)).

## 9 Ufficio

- Scrivania e schermo puliti: documenti riservati non lasciati in
  vista, schermo bloccato quando ci si allontana.
- L'ultimo che esce chiude a chiave la porta dell'ufficio e controlla
  che finestre e luci siano chiuse; nessun documento dei clienti resta
  sulle scrivanie.
- Gli ospiti sono accompagnati e non usano i portatili aziendali.
- Le chiavi della sede sono personali; consegna e restituzione
  nel registro [MDPR05.1.U](MDPR05.1.U%20-%20Gestione%20chiavi.md).
- I documenti cartacei riservati si distruggono, non si buttano interi.
- Gli ospiti non ricevono la password della rete Wi-Fi aziendale: se
  serve, usano la connessione del proprio telefono o un hotspot di un
  telefono dell'ufficio (decisione del 18/11/2026).
- In ufficio non ci sono stampanti.

## 10 Controlli della Società

Gli strumenti descritti sono strumenti di lavoro. Vectorlab non usa
strumenti di controllo a distanza dell'attività delle persone e non
legge il contenuto della posta o dei file.

Gli amministratori possono vedere, per sicurezza e gestione: gli
accessi e le attività registrate dalla console di Google Workspace,
dagli strumenti di ClickUp e GitHub, lo stato dei portatili (cifratura,
aggiornamenti) durante i controlli dell'IT. Questi dati si usano solo
per sicurezza, gestione degli incidenti e degli accessi, nel rispetto
dell'art. 4 della L. 300/1970 e del Regolamento UE 2016/679;
l'informativa ai dipendenti è *[ALPR31.2.A](../A_CONFORMITA_/ALPR31.2.A%20-%20Informativa%20Privacy%20Dipendenti.md)*.

L'accesso alla casella di una persona assente o uscita segue [PR05.1](PR05.1%20-%20Gestione%20del%20personale.md)
(«Casella email e account Google Workspace»).

## 11 Violazioni e processo disciplinare

Una violazione di questo regolamento, delle politiche e delle
procedure del sistema di gestione è trattata così:

1. **Segnalazione.** Chiunque se ne accorga la segnala a RSGI o a
   sicurezza@vectorlab-cg.com. Le violazioni emergono anche da audit,
   incidenti ([PR27.1](../A_EVENTI%20%26%20INCIDENTI/PR27.1%20-%20Gestione%20Incidenti%20e%20Data%20Breach.md)) e controlli dell'IT.
2. **Prima di tutto la sicurezza.** Se serve, l'IT sospende subito
   gli accessi interessati e mette al sicuro le informazioni; l'evento
   si registra nella lista ClickUp «Incidenti»
   ([PR13.1](../10_GESTIONE%20NON%20CONFORMITA_%20E%20MIGLIORAMENTO/PR13.1%20-%20Gestione%20delle%20Non%20Conformit%C3%A0%20e%20Azioni%20di%20Miglioramento.md)).
3. **Valutazione.** L'Amministratore Unico, con RSGI, valuta i fatti,
   la gravità, l'intenzionalità e se la violazione si è ripetuta.
   Un errore in buona fede segnalato subito si gestisce con
   formazione e azioni correttive, non con sanzioni.
4. **Dipendenti.** Le sanzioni sono quelle del codice disciplinare
   del contratto collettivo applicato, affisso in ufficio, nel
   rispetto dell'art. 7 della L. 300/1970: contestazione scritta,
   almeno 5 giorni per le difese, poi la decisione.
5. **Collaboratori, IT esterno e fornitori.** Si applicano le
   conseguenze previste dal contratto (fino alla risoluzione) e la
   revoca degli accessi.
6. **Registrazione.** Il procedimento si registra nel modulo
   *[MDPR05.1.H](MDPR05.1.H%20-%20Processo%20Disciplinare.md) - Processo Disciplinare*, conservato in modo riservato.

## 12 Riferimenti alle norme

| Requisito | Dove nel regolamento |
| --- | --- |
| UNI CEI EN ISO/IEC 27001:2024+A1:2024, A.5.10 Uso accettabile delle informazioni e degli altri asset relativi | §5, §6, §7 |
| 27001:2024+A1, A.5.17 Informazioni di autenticazione | §2 |
| 27001:2024+A1, A.6.7 Lavoro a distanza | §3, §4 |
| 27001:2024+A1, A.6.4 Processo disciplinare | §11 |
| 27001:2024+A1, A.6.8 Segnalazione degli eventi relativi alla sicurezza delle informazioni | §8 |
| 27001:2024+A1, A.7.7 Schermo e scrivania puliti | §3, §9 |
| 27001:2024+A1, A.7.9 Sicurezza degli asset all'esterno delle sedi | §3 |
| 27001:2024+A1, A.8.1 Endpoint degli utenti | §3, §4 |
| 27001:2024+A1, A.8.7 Protezione dal malware | §3 |
| L. 300/1970, art. 4; Regolamento UE 2016/679 | §10 |
| L. 300/1970, art. 7 | §11 |

