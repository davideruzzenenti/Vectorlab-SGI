# MDPR26.1.B - Elenco fornitori qualificati

### Revisioni

| **Rev.** | **Data**   | **Descrizione** | **Redatto** | **Approvato** | **Classificazione** |
| -------- | ---------- | --------------- | ----------- | ------------- | --- |
| 0.0 | 23/11/2026 | Bozza per audit interno | RSGI | — | Interno |
| 1.0 | 30/11/2026 | Emissione | RSGI | CEO | Interno |

> **Tipo di documento:** Registro. Si aggiorna direttamente in questo file a ogni nuovo fornitore o cambiamento e dopo la valutazione annuale. Lo aggiorna l'Amministrazione.

## 1 Scopo

Il registro elenca i fornitori ai quali Vectorlab affida attività o
processi che rientrano nel campo di applicazione del Sistema di
Gestione Integrato (attività svolte presso terzi), con la loro
classificazione di criticità secondo [PR26.1](PR26.1%20-%20Gestione%20dei%20fornitori.md). Risponde anche alla
richiesta dell'ente di certificazione di un «elenco delle attività
svolte presso terzi».

I servizi applicativi (es. la piattaforma di automazione n8n, asset A0022)
sono installati e gestiti da Vectorlab sul server dedicato Aruba: la
gestione applicativa è interna, l'infrastruttura fisica e il data center
sono del fornitore (voce 1).

Non sono elencati i fornitori senza impatto sul SGI (ristorazione,
viaggi, cancelleria, acquisti occasionali di attrezzature).
Non sono elencati nemmeno i consulenti tecnici esterni: lavorano con un
contratto diretto con il cliente, per il quale Vectorlab gestisce solo la
parte amministrativa e contabile, oppure svolgono lavori interni fuori dal
campo del SGI. Non è sviluppo affidato all'esterno da Vectorlab: per
questo il controllo 8.30 della SoA è escluso ([PO25](../A_PROGETTAZIONE%20%26%20SVILUPPO%20SICURO/PO25%20-%20Sviluppo%20Sicuro.md) §6).
L'anagrafica amministrativa completa è tenuta dall'Amministrazione.

Legenda **impatto sulla sicurezza delle informazioni** ([PR26.1](PR26.1%20-%20Gestione%20dei%20fornitori.md)):

- **A** – accesso diretto alle informazioni di Vectorlab o dei clienti;
- **B** – svolge attività necessarie alla sicurezza delle informazioni senza accedere alle informazioni;
- **C** – non accede alle informazioni ma può introdurre rischi;
- **—** – nessun impatto.

Stato della qualifica ([PR26.1](PR26.1%20-%20Gestione%20dei%20fornitori.md) §7): **Q** qualificato, **QR** qualificato con riserva,
**R** respinto, **DV** da valutare, **D** dismesso. Per i fornitori cloud la qualifica si
basa sulle certificazioni pubbliche del fornitore (es. ISO/IEC 27001) e
sulle condizioni contrattuali standard (DPA), secondo [PR26.1](PR26.1%20-%20Gestione%20dei%20fornitori.md) §6.

## 2 Servizi ICT e cloud

| # | Fornitore | Attività svolta per Vectorlab | Critico 9001 | Critico 27001 | Impatto | Su cosa ha impatto | Dati personali (art. 28 GDPR) | Requisiti contrattuali applicati | Qualifica | Motivo della qualifica | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Aruba S.p.A. | Server dedicato (bare-metal) in data center Aruba, gestito da Vectorlab: siti web aziendali e Ynsera, API e servizi interni, n8n, gestione credenziali, ambienti di sviluppo e demo per i clienti, game server (asset A0011, A0018, A0020, A0022–A0025) | SI | SI | A | Tutta l'infrastruttura applicativa; dati dei clienti negli ambienti di sviluppo e demo | SI | Termini di servizio | DV | Da valutare | Fornitore più critico. Account intestato a Vectorlab e pagato da Vectorlab; credenziali del pannello all'Amministrazione |
| 2 | Google (Google Workspace / Google Cloud Italy S.r.l.) | Posta elettronica, archiviazione documentale, collaborazione (A0016; dati amministrativi, contratti, personale) | SI | SI | A | Posta, documenti amministrativi, contratti, dati del personale | SI | Termini di servizio; DPA standard Google | DV | Da valutare; DPA standard accettato | — |
| 3 | GitHub, Inc. | Repository del codice sorgente, anche di proprietà dei clienti (A0039) | SI | SI | A | Codice sorgente, anche dei clienti (A0039, criticità 5) | SI | Termini di servizio; trasferimento USA con Data Privacy Framework | DV | Da valutare | — |
| 4 | Mango Technologies, Inc. (ClickUp) | Gestione progetti, ticketing, CRM, promemoria (A0014, A0015) | SI | SI | A | Commesse, offerte, dati di contatto dei clienti | SI | Termini di servizio; trasferimento USA | DV | Da valutare | — |
| 5 | Bitwarden, Inc. | Gestione delle credenziali aziendali | NO | SI | B | Credenziali di accesso ai sistemi aziendali e dei clienti | NO | — | DV | Da valutare | — |
| 6 | Anthropic, OpenAI | Servizi di intelligenza artificiale usati nel lavoro | NO | SI | A | Testi e codice inseriti negli strumenti | da verificare | — | DV | Da valutare | Definire quali dati dei clienti possono essere inseriti (AI Act, [PO15](../A_CLASSIFICAZIONE%20INFORMAZIONI/PO15%20-%20Politica%20Classificazione%20Informazioni.md)) |
| 7 | Discord | Messaggistica interna (A0017) | NO | SI | A | Messaggi interni, senza dati dei clienti né credenziali | SI | Termini di servizio | DV | Da valutare; rischio accettato dall'Amministratore Unico il 18/11/2026 | Uso ammesso con le regole di [REG01](../7_GESTIONE%20RISORSE/REG01%20-%20Regolamento%20sull%E2%80%99utilizzo%20degli%20strumenti%20aziendali.md) §5 |
| 8 | Fastweb S.p.A. | Connettività internet e telefonia mobile della sede | NO | SI | C | Connessione internet e telefonia della sede | NO | Contratto di fornitura | DV | Da valutare | — |
| 9 | Bunny.net, GoDaddy | CDN, registrazione domini e certificati SSL (GoDaddy) | NO | SI | C | Disponibilità dei siti e dei domini | NO | Termini di servizio | DV | Da valutare | — |
| 10 | iubenda S.r.l. | Gestione cookie e informative del sito | NO | NO | — | Consensi dei visitatori del sito | SI | — | DV | Da valutare | — |
| 11 | InfoCert / Tinexta InfoCert S.p.A., Namirial S.p.A., Actalis S.p.A. | Firma digitale, PEC, certificati SSL dei siti (Actalis) | NO | SI | B | Firma dei documenti, PEC, certificati SSL dei siti | NO | Contratti di servizio | DV | Da valutare | Certificati SSL da Actalis e GoDaddy con abbonamento annuale, ancora necessario; rinnovo automatico (ACME) da verificare |
| 12 | BrowserStack, Figma | Test su dispositivi, progettazione interfacce | SI | SI | A | Materiale dei clienti (schermate, progetti grafici) | da verificare | Termini di servizio | DV | Da valutare | — |

## 3 Servizi professionali

| # | Fornitore | Attività svolta per Vectorlab | Critico 9001 | Critico 27001 | Impatto | Su cosa ha impatto | Dati personali (art. 28 GDPR) | Requisiti contrattuali applicati | Qualifica | Motivo della qualifica | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 13 | Andrei Apostu (libero professionista) | Amministrazione di sistema e gestione IT | SI | SI | A | Tutti i sistemi aziendali, come amministratore | SI | Incarico, accordo di riservatezza ([ALPR26.1.B.3](ALPR26.1.B.3%20-%20Accordo%20di%20Riservatezza%20con%20le%20Terze%20Parti.md)) e nomina ad Amministratore di Sistema ([ALPO31.A](../A_CONFORMITA_/ALPO31.A%20-%20Lettera%20incarico%20AdS.md)): da fare | DV | Da valutare; accordi da firmare | — |
| 15 | ABCD Lavoro S.r.l. – S.T.P. | Elaborazione paghe e consulenza del lavoro | NO | SI | A | Dati dei dipendenti | SI | Contratto firmato | DV | Da valutare; contratto firmato | Ruolo GDPR indicato dall'Amministrazione: titolare autonomo [DA VERIFICARE] |
| 16 | Commercialista / elaborazione contabile (Cerra Alessandro, SMRTAX S.r.l.) | Contabilità e adempimenti fiscali | NO | SI | A | Dati contabili e fiscali | SI | Contratto firmato | DV | Da valutare; contratto firmato | — |
| 17 | Nextage S.r.l. | Consulenza per il Sistema di Gestione Integrato, analisi dei rischi (strumento ERA) | SI | SI | A | Documenti del SGI e analisi dei rischi | SI | Contratto firmato | DV | Da valutare; contratto firmato | — |
| 18 | 2 SPAM Sicurezza sul Lavoro S.a.s., Sicurnet Liguria S.r.l., medico competente | Supporto alla sicurezza sul lavoro, formazione, sorveglianza sanitaria | NO | NO | — | Dati sanitari e di formazione del personale | SI | D.Lgs. 81/2008 | DV | Da valutare | — |
| 22 | Davide Ruzzenenti | RSGI, gestione dei progetti e sviluppo commerciale | SI | SI | A | Informazioni aziendali e dei clienti | da verificare | Contratto e accordo di riservatezza: da fare | DV | Da valutare; accordi da firmare | — |
| 23 | Francesco Cappetti | Amministrazione e Referente Privacy | SI | SI | A | Dati amministrativi, del personale e privacy | da verificare | Contratto e accordo di riservatezza: da fare | DV | Da valutare; accordi da firmare | — |
| 24 | Z1 | Marketing e comunicazione | NO | da verificare | da verificare | Da verificare (sito, account social, materiali dei clienti, dati di contatto) | da verificare | Da verificare se serve l'accordo di riservatezza ([ALPR26.1.B.3](ALPR26.1.B.3%20-%20Accordo%20di%20Riservatezza%20con%20le%20Terze%20Parti.md)) | DV | Da valutare | Stabilire impatto e ruolo GDPR |

## 4 Sede e servizi generali

| # | Fornitore | Attività svolta per Vectorlab | Critico 9001 | Critico 27001 | Impatto | Su cosa ha impatto | Dati personali (art. 28 GDPR) | Requisiti contrattuali applicati | Qualifica | Motivo della qualifica | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 19 | San Giorgio Immobiliare S.r.l. | Locazione della sede | NO | SI | C | Sicurezza fisica dell'edificio | NO | Contratto di locazione | DV | Da valutare | Vedi [PR18.1](../A_SICUREZZA%20FISICA%20AMBIENTALE/PR18.1%20-%20Gestione%20sicurezza%20fisica%20e%20ambientale.md) |
| 20 | Splash Service S.r.l. | Pulizia dei locali | NO | SI | C | Accesso fisico ai locali | NO | Accordo di riservatezza richiesto da [PR18.1](../A_SICUREZZA%20FISICA%20AMBIENTALE/PR18.1%20-%20Gestione%20sicurezza%20fisica%20e%20ambientale.md): da firmare | DV | Da valutare; accordo da firmare | — |
| 21 | Enel Energia S.p.A. / Fastweb energia | Energia elettrica | NO | SI | C | Alimentazione elettrica della sede | NO | Contratto di fornitura | DV | Da valutare | — |

## 5 Da completare

Per ogni fornitore critico (Critico 9001 o 27001 = SI) l'Amministrazione,
con il supporto di RSGI, completa:

- valutazione e stato della qualifica ([PR26.1](PR26.1%20-%20Gestione%20dei%20fornitori.md));
- accordo di riservatezza ([ALPR26.1.B.3](ALPR26.1.B.3%20-%20Accordo%20di%20Riservatezza%20con%20le%20Terze%20Parti.md)) e comunicazione SGSI
  controfirmata ([ALPR26.1.A](ALPR26.1.A%20-%20Comunicazione%20e%20requisiti%20di%20sicurezza%20per%20i%20fornitori.md)), dove applicabili;
- nomina a responsabile del trattamento ([ALPR26.1.D](ALPR26.1.D%20-%20Nomina%20Responsabile%20Trattamenti%20Dati%20Personali.md)) o DPA del
  fornitore, per chi tratta dati personali per conto di Vectorlab;
- riferimento interno, contatti, SLA e modalità di fine servizio.

Il registro è riesaminato almeno una volta l'anno e a ogni nuovo
fornitore critico.

## 6 Valutazione annuale

Una volta l'anno, prima del
Riesame della Direzione, l'Amministrazione con RSGI valuta ogni
fornitore critico con tre voti da 1 a 10:

- **Q** – qualità e affidabilità del servizio (disservizi, errori, supporto);
- **T** – rispetto dei tempi e degli impegni;
- **S** – rispetto dei requisiti di sicurezza e, per i responsabili del
  trattamento, degli obblighi dell'art. 28 GDPR (6 se non ci sono
  requisiti di sicurezza da verificare).

Esito sulla media: 7 o più **Q** qualificato; da 5 a 6,9 **QR**
qualificato con riserva, con un'azione nella lista «Non conformità e
miglioramento» e una nuova valutazione entro 6 mesi; sotto 5 **R**
respinto, da sostituire o da gestire come rischio. Un incidente o una NC
causata dal fornitore si annota nella valutazione dell'anno. Per ogni
fornitore si scrive in breve il motivo dei voti e le evidenze usate
(certificazioni, contratto o DPA, NC e incidenti, qualità del servizio:
[PR26.1](PR26.1%20-%20Gestione%20dei%20fornitori.md) §7).

| # | Fornitore | Data | Q | T | S | Media | Esito | Motivo ed evidenze (certificazioni, contratto/DPA, NC, incidenti) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | | |

