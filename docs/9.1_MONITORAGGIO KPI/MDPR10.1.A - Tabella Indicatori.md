# MDPR10.1.A - Tabella Indicatori

## Cover

| **Rev.** | **Data**   | **Descrizione** | **Redatto** | **Approvato** | **Classificazione** |
| -------- | ---------- | --------------- | ----------- | ------------- | ------------------- |
| 0.0 | 23/11/2026 | Bozza per audit interno | RSGI | — | Interno |
| 1.0 | 30/11/2026 | Emissione | RSGI | CEO | Interno |

> **Tipo di documento:** Registro. Regole ed elenco degli indicatori si aggiornano direttamente in questo file quando cambia un indicatore. I valori di ogni anno non si scrivono qui: si raccolgono nella lista ClickUp «Raccolta KPI». Lo aggiorna RSGI.

## Regole del monitoraggio

Cosa Vectorlab misura per capire se il Sistema di Gestione Integrato
funziona, chi raccoglie i dati, quando, e come i risultati portano ad
azioni. Vale per tutti i processi del SGI; gli indicatori sono pochi e
ognuno ha un responsabile: si misura solo ciò che serve a decidere.

### Responsabilità

| Ruolo | Compiti |
| --- | --- |
| Amministratore Unico | Approva indicatori, obiettivi e soglie; decide le azioni nel Riesame |
| RSGI | Tiene la Tabella Indicatori, raccoglie i valori dai responsabili, li analizza e li porta al Riesame |
| Responsabile di ogni indicatore | Fornisce il valore a ogni scadenza, con l'evidenza (colonna «Responsabile» della tabella) |
| PM | Segnala a RSGI i clienti attivi a cui inviare il questionario di soddisfazione; scrive nel task Prospect la data di consegna concordata con il cliente e la data di chiusura della commessa (indicatore CM1, [PR35.1](../8.2_PRODOTTI%20%26%20SERVIZI/PR35.1%20-%20Digital.md)) |

### Gestione degli indicatori

Per ogni indicatore la tabella più sotto indica: cosa si misura e con quale formula, obiettivo, soglia di
accettabilità, frequenza, fonte dei dati e responsabile.

1. **Definizione.** RSGI propone gli indicatori, l'Amministratore Unico li
   approva. Ogni indicatore deve dare risultati ripetibili e confrontabili
   nel tempo, e avere una fonte dati che esiste davvero (registro, lista
   ClickUp, console di un servizio).
2. **Raccolta.** Gli indicatori si rilevano una volta l'anno, prima del
   Riesame della Direzione, in ClickUp nella lista «Raccolta KPI»
   (cartella SGI › KPI), che ha un task per ogni indicatore. Il
   responsabile scrive nel task il valore dell'anno, con il riferimento
   all'evidenza (registro, lista o documento da cui viene il dato). RSGI
   lo confronta con obiettivo e soglia, segna l'esito (raggiunto / non
   raggiunto) e riporta il valore in questo documento, nella colonna
   «Valore anno», o nella sua copia annuale in `B_REGISTRAZIONI/Monitoraggio KPI/[aaaa]/`.
   I dati di partenza restano dove nascono (task Prospect, lista «Non
   conformità e miglioramento», registri del SGI): la lista «Raccolta
   KPI» contiene solo i valori annuali.
3. **Analisi.** RSGI confronta il valore con obiettivo e soglia:
   - sotto soglia: apre un'azione nella lista ClickUp «Non conformità e
     miglioramento» ([PR13.1](../10_GESTIONE%20NON%20CONFORMITA_%20E%20MIGLIORAMENTO/PR13.1%20-%20Gestione%20delle%20Non%20Conformit%C3%A0%20e%20Azioni%20di%20Miglioramento.md));
   - tra soglia e obiettivo: lo segnala nel Riesame.
4. **Riesame.** Una volta l'anno RSGI porta al Riesame della Direzione
   ([PR12.1](../9.3_RIESAME%20DIREZIONE/PR12.1%20-%20Riesame%20della%20Direzione.md)) l'andamento di tutti gli indicatori. L'Amministratore Unico
   decide azioni, nuovi obiettivi e indicatori da cambiare o togliere.

Gli obiettivi del Sistema di Gestione e il loro avanzamento sono in
[MDPO03.A](../6.2_OBIETTIVI/MDPO03.A%20-%20Lista%20Obiettivi.md); quando un obiettivo si misura con un indicatore, il rimando è
nella tabella più sotto.

### Soddisfazione del cliente

1. Una volta l'anno, almeno un mese prima del Riesame della Direzione,
   RSGI manda a tutti i clienti attivi nell'anno il questionario di
   soddisfazione [MDPR10.1.C](MDPR10.1.C%20-%20Questionario%20Soddisfazione%20Cliente.md): una e-mail con il link al form ClickUp
   (6 domande, voto da 1 a 4).
2. Ogni risposta al form crea un task in ClickUp con i 6 voti; RSGI
   sollecita chi non risponde entro due settimane.
3. Una volta l'anno, prima del Riesame della Direzione, RSGI riassume le risposte in [MDPR10.1.B](MDPR10.1.B%20%20-%20Analisi%20Soddisfazione%20Cliente.md) e aggiorna
   l'indicatore PS5. Un voto basso o un commento negativo si tratta come
   reclamo (indicatore PS4) e si registra nella lista ClickUp «Non
   conformità e miglioramento».

Contano come informazioni sulla soddisfazione anche reclami, complimenti
e richieste dei clienti ricevuti durante il lavoro: il PM li segnala a
RSGI.

### Verifiche tecniche

Le verifiche periodiche che producono dati per gli indicatori (prove di
ripristino, revisione degli accessi, operato degli amministratori di
sistema, scansioni delle vulnerabilità) sono pianificate in [MDPR11.1.A](../9.2_AUDIT%20INTERNO/MDPR11.1.A%20-%20Programma%20Audit.md) §6
e descritte nelle procedure di riferimento ([PR21.1](../A_BACKUP%20%26%20RESTORE/PR21.1%20-%20Gestione%20dei%20Backup%20e%20Restore.md), [PR16.1](../A_ACCESSI/PR16.1%20-%20Gestione%20degli%20Accessi.md), [PR23.1](../A_MINACCE%20%26%20VULNERABILITA_/PR23.1%20-%20Gestione%20delle%20Minacce%20e%20delle%20Vulnerabilit%C3%A0%20Tecniche.md),
[PR32.1](../A_ASSET%20%26%20CONFIGURAZIONE/PR32.1%20-%20Gestione%20delle%20Configurazioni%20e%20dell%27Infrastruttura%20IT.md)).

### Registrazioni

| Registrazione | Dove | Chi | Conservazione |
| --- | --- | --- | --- |
| Valori annuali degli indicatori | Lista ClickUp «Raccolta KPI» (SGI › KPI), un task per indicatore | Responsabili degli indicatori; RSGI | 3 anni |
| Tabella Indicatori con i valori | Questo documento, repo SGI | RSGI | 3 anni |
| Risposte ai questionari e sintesi | Risposte nella lista ClickUp «Soddisfazione clienti» (SGI › KPI); sintesi in [MDPR10.1.B](MDPR10.1.B%20%20-%20Analisi%20Soddisfazione%20Cliente.md) | RSGI | 3 anni |
| Azioni per indicatori sotto soglia | Lista ClickUp «Non conformità e miglioramento» | RSGI | 3 anni |
| Analisi annuale | Verbale del Riesame della Direzione | RSGI | 3 anni |

## Indicatori

Indicatori di monitoraggio del Sistema di Gestione Integrato. I
valori si registrano una volta l'anno, prima del Riesame, nella colonna
«Valore anno» e si analizzano nel Riesame della Direzione ([PR12.1](../9.3_RIESAME%20DIREZIONE/PR12.1%20-%20Riesame%20della%20Direzione.md)). Ultimo aggiornamento:
GG/MM/AAAA.

Gli indicatori sono ordinati per processo, come nella mappa dei processi
[ALPO02.A](../4_CONTESTO/ALPO02.A%20-%20Contesto%20e%20Processi.md): ogni processo che produce un risultato misurabile ha
almeno un indicatore. Non hanno un indicatore proprio il Riesame della
Direzione e il monitoraggio stesso (usano gli indicatori), la sicurezza
fisica, i documenti e la comunicazione (verificati con gli audit
interni). Per «Cambiamenti e continuità» l'indicatore si definirà con
la revisione della gestione dei cambiamenti; fino ad allora la
continuità è coperta dalle prove di ripristino (SO3).

Per il 2026 AR2 è
non applicabile: il piano di trattamento non prevede azioni (rischi
accettati).

| Processo | ID | Requisito / Controllo | KPI | Formula | Valore anno | Obiettivo | Soglia di accettabilità | Frequenza | Fonte dei dati | Responsabile |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Contesto e rischi | AR2 | 6.1.3 (27001) | Attuazione del piano di trattamento dei rischi | Azioni del piano completate entro i tempi / azioni previste (%) |  | 100% | ≥ 80% | Annuale, prima del Riesame | Piano di trattamento [MDPR33.1.B](../B_REGISTRAZIONI/Analisi%20dei%20Rischi/2026/MDPR33.1.B%20-%20Piano%20di%20Trattamento%20dei%20Rischi%20-%202026.md) | CISO |
| Politica e obiettivi | OB1 | 6.2 | Obiettivi raggiunti | Obiettivi raggiunti / obiettivi dell'anno (%) |  | ≥ 80% | ≥ 60% | Annuale, prima del Riesame | Lista Obiettivi [MDPO03.A](../6.2_OBIETTIVI/MDPO03.A%20-%20Lista%20Obiettivi.md) | RSGI |
| Commerciale | GC2 | 8.2 (9001) | Efficacia del processo commerciale | Offerte accettate / offerte emesse nell'anno (%) |  | ≥ 30% | ≥ 20% | Annuale, prima del Riesame | Cartella offerte su Drive | Business Development |
| Commerciale | GC3 | 8.2 (9001) | Andamento del fatturato | Variazione del fatturato rispetto all'anno precedente (%) |  | +5% | ≥ 0% | Annuale, prima del Riesame | Bilancio di esercizio | Amministrazione |
| Commessa | CM1 | 8.5.1 (9001) | Commesse consegnate in tempo | Commesse chiuse entro la data di consegna concordata / commesse chiuse nell'anno (%) |  | ≥ 90% | ≥ 75% | Annuale, prima del Riesame | Task Prospect in ClickUp: data concordata e data di chiusura ([PR35.1](../8.2_PRODOTTI%20%26%20SERVIZI/PR35.1%20-%20Digital.md)) | PM |
| Cliente | PS5 | 9.1.2 (9001) | Soddisfazione del cliente | Media generale dei voti al questionario [MDPR10.1.C](MDPR10.1.C%20-%20Questionario%20Soddisfazione%20Cliente.md) (scala 1–4) |  | ≥ 3 | ≥ 2,5 | Annuale, prima del Riesame | Form ClickUp del questionario; sintesi in [MDPR10.1.B](MDPR10.1.B%20%20-%20Analisi%20Soddisfazione%20Cliente.md) | RSGI |
| Cliente | PS4 | 9.1.2 / 10.2 (9001) | Reclami clienti | Numero di reclami ricevuti dai clienti nell'anno |  | 0 | ≤ 2 | Annuale, prima del Riesame | Task Prospect; lista ClickUp «Non conformità e miglioramento» | RSGI |
| Personale | RU1 | 7.2 / 7.3; A.6.3 | Formazione sul sistema di gestione | Persone formate sul sistema di gestione / totale del personale (%) |  | 100% | ≥ 90% | Annuale, prima del Riesame | Prese visione e registri presenze | Risorse Umane |
| Fornitori | RF6 | A.5.20 | Accordi di riservatezza con i fornitori critici | Fornitori critici con NDA firmato / fornitori critici (%) |  | 100% | 100% | Annuale, prima del Riesame | Elenco fornitori qualificati [MDPR26.1.B](../A_FORNITORI/MDPR26.1.B%20-%20Elenco%20fornitori%20qualificati.md) | Amministrazione |
| Fornitori | FO1 | 8.4 (9001); A.5.22 | Fornitori critici affidabili | Fornitori critici con media della valutazione annuale ≥ 7 / fornitori critici (%) |  | 100% | ≥ 80% | Annuale, prima del Riesame | Valutazione annuale in [MDPR26.1.B](../A_FORNITORI/MDPR26.1.B%20-%20Elenco%20fornitori%20qualificati.md) §6 | Amministrazione |
| Infrastruttura IT | CN1 | A.8.1 / A.8.24 | Portatili cifrati | Portatili con disco cifrato / totale portatili (%) |  | 100% | ≥ 90% | Annuale, prima del Riesame | Verifica sui portatili | CTO |
| Accessi e backup | DA1 | A.5.18 | Revisione dei diritti di accesso | Numero di revisioni delle utenze nell'anno |  | 1 | 1 | Annuale, prima del Riesame | Task ClickUp della revisione annuale ([PR16.1](../A_ACCESSI/PR16.1%20-%20Gestione%20degli%20Accessi.md) §6) | RSGI |
| Accessi e backup | SO3 | A.8.13 | Prove di ripristino | Ripristini riusciti / ripristini provati (%) |  | 100% | 100% | Annuale, prima del Riesame | Piano di Restore [MDPR21.1.A](../A_BACKUP%20%26%20RESTORE/MDPR21.1.A%20-%20Piano%20di%20Restore.md) | System Administrator |
| Privacy | IN4 | A.5.34 | Data breach | Numero di violazioni di dati personali nell'anno |  | 0 | 0 | Annuale, prima del Riesame | Registro Data Breach [MDPR27.1.A](../A_EVENTI%20%26%20INCIDENTI/MDPR27.1.A%20-%20Registro%20Data%20Breach.md) | Referente Privacy |
| Audit interno | AU1 | 9.2 | Audit svolti come previsto | Audit interni svolti / audit pianificati nel programma (%) |  | 100% | ≥ 80% | Annuale, prima del Riesame | Programma Audit [MDPR11.1.A](../9.2_AUDIT%20INTERNO/MDPR11.1.A%20-%20Programma%20Audit.md) | RSGI |
| NC e incidenti | PS1 | 10.1–10.3 | Azioni di miglioramento chiuse in tempo | Azioni chiuse entro la data prevista / azioni previste (%) |  | ≥ 80% | ≥ 60% | Annuale, prima del Riesame | Lista ClickUp «Non conformità e miglioramento» | RSGI |
| NC e incidenti | PS3 | 10.2 | Rilievi chiusi in ritardo | Rilievi chiusi oltre la data prevista / totale rilievi (%) |  | ≤ 20% | ≤ 40% | Annuale, prima del Riesame | Lista ClickUp «Non conformità e miglioramento» | RSGI |
| NC e incidenti | IN1 | A.5.24–5.27 | Incidenti di sicurezza critici | Numero di incidenti di sicurezza critici nell'anno |  | 0 | ≤ 1 | Annuale, prima del Riesame | Registro incidenti ([PR27.1](../A_EVENTI%20%26%20INCIDENTI/PR27.1%20-%20Gestione%20Incidenti%20e%20Data%20Breach.md)) | CISO |

## Riferimenti

- ISO 9001:2026 e UNI CEI EN ISO/IEC 27001:2024+A1:2024, 9.1 Monitoraggio, misurazione, analisi e valutazione; ISO 9001:2026, 9.1.2 Soddisfazione del cliente
