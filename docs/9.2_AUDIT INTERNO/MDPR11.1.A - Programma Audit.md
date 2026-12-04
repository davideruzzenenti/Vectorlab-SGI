# MDPR11.1.A - Programma Audit

### Revisioni

| **Rev.** | **Data**   | **Descrizione** | **Redatto** | **Approvato** | **Classificazione** |
| -------- | ---------- | --------------- | ----------- | ------------- | --- |
| 0.0 | 23/11/2026 | Bozza per audit interno | RSGI | — | Interno |
| 1.0 | 30/11/2026 | Emissione | RSGI | CEO | Interno |

> **Tipo di documento:** Registro. Si aggiorna direttamente in questo file ogni anno, dopo l'audit, e quando si aggiunge un audit straordinario. Lo aggiorna RSGI.

## 1 Impostazione del programma

| Voce | Contenuto |
| --- | --- |
| Periodo | Triennio 2026–2028 (un audit interno all'anno, più audit straordinari se necessari: [PR11.1](PR11.1%20-%20Audit%20Interno.md) §2.5) |
| Tipo di audit | Audit interno di prima parte sul Sistema di Gestione Integrato (ISO 9001 + ISO/IEC 27001) |
| Criteri | ISO 9001:2015 (norma di certificazione) e ISO 9001:2026 (su cui è impostato il sistema); UNI CEI EN ISO/IEC 27001:2024+A1:2024 (Annex A come da SoA in vigore); documenti del SGI; requisiti cogenti di [MDPO29.C](../A_CONFORMITA_/MDPO29.C%20-%20Elenco%20leggi%2C%20regolamenti%20e%20norme%20applicabili.md); requisiti contrattuali dei clienti |
| Metodo | Interviste, esame di documenti e registrazioni, verifica a campione delle evidenze negli strumenti (repository, ClickUp, Google Workspace, console dei servizi cloud); checklist [MDPR11.1.D](MDPR11.1.D%20-%20Checklist%20Audit%20Interno%2027001.md) (27001) e [MDPR11.1.L](MDPR11.1.L%20-%20Checklist%20Audit%20Interno%209001.md) (9001). In presenza in sede, con parti da remoto se concordato |
| Auditor | Auditor esterno qualificato secondo [PR11.1](PR11.1%20-%20Audit%20Interno.md) §2.4 (lead auditor ISO 9001 e ISO/IEC 27001), indipendente dalle aree verificate. Per il 2026: un responsabile dell'audit e un secondo auditor di Nextage (piano [MDPR11.1.B](MDPR11.1.B%20-%20Piano%20di%20Audit%20e%20Report.md) I/2026), auditor esterne di Nextage che non hanno redatto la documentazione del Sistema |
| Siti | Unico sito: Piazza Borgo Pila 39/22, piano 8, 16129 Genova, più i servizi cloud nel campo di applicazione ([PO02](../4_CONTESTO/PO02%20-%20Gestione%20del%20Contesto.md) §4) |
| Durata stimata | 2026: 2 giornate con 2 auditor, circa 4 giorni/uomo (primo audit, copertura completa). Dal 2027: circa 2 giorni/uomo all'anno (organizzazione di circa 10 persone, sistema integrato su un sito) |
| Esiti | Piano e report in [MDPR11.1.B](MDPR11.1.B%20-%20Piano%20di%20Audit%20e%20Report.md); non conformità e azioni secondo [PR13.1](../10_GESTIONE%20NON%20CONFORMITA_%20E%20MIGLIORAMENTO/PR13.1%20-%20Gestione%20delle%20Non%20Conformit%C3%A0%20e%20Azioni%20di%20Miglioramento.md); risultati riportati nel Riesame della Direzione ([PR12.1](../9.3_RIESAME%20DIREZIONE/PR12.1%20-%20Riesame%20della%20Direzione.md)) |

## 2 Calendario

| Anno | Periodo | Copertura | Note |
| --- | --- | --- | --- |
| 2026 | 25–26 novembre 2026 | **Completa**: tutti i requisiti 4–10 di entrambe le norme e tutti i controlli applicabili dell'Annex A | Primo audit, prima della certificazione: deve chiudersi in tempo per il Riesame della Direzione e lo stage 1 RINA (15 dicembre 2026) |
| 2027 | Ottobre 2027 | Requisiti 4–10 completi + temi dell'Annex A marcati «2027» o «Ogni anno» | Prima della sorveglianza RINA |
| 2028 | Ottobre 2028 | Requisiti 4–10 completi + temi dell'Annex A marcati «2028» o «Ogni anno» | Prima del rinnovo |

I requisiti dei capitoli 4–10 sono verificati ogni anno. I temi
dell'Annex A sono verificati tutti nel 2026; negli anni successivi
quelli a rischio più alto («Ogni anno») restano annuali, gli altri sono
distribuiti tra 2027 e 2028.

## 3 Aree, processi e funzioni

| Processo / tema | Requisiti | Sistema | Funzione verificata | 2026 | 2027 | 2028 |
| --- | --- | --- | --- | --- | --- | --- |
| Contesto dell'organizzazione e campo di applicazione | 4 | SGI | Direzione, RSGI | ✔ | ✔ | ✔ |
| Leadership, politica, ruoli | 5; A.5.1, A.5.2, A.5.4 | SGI | Direzione | ✔ | ✔ | ✔ |
| Rischi e opportunità, obiettivi, cambiamenti | 6; A.8.32 | SGI | Direzione, RSGI, CTO | ✔ | ✔ | ✔ |
| Risorse, competenze, consapevolezza, comunicazione | 7.1–7.4 | SGI | HR, Direzione | ✔ | ✔ | ✔ |
| Informazioni documentate | 7.5; A.5.37 | SGI | RSGI | ✔ | ✔ | ✔ |
| Pianificazione e controllo operativo, valutazione e trattamento dei rischi di sicurezza | 8.1–8.3 (27001) | SGSI | RSGI, CISO | ✔ | ✔ | ✔ |
| Gestione del cliente e offerte | 8.2 (9001) | SGQ | Business Development | ✔ | ✔ | ✔ |
| Progettazione e sviluppo del software | 8.3 (9001); A.5.8, A.8.25–A.8.29, A.8.31, A.8.33 | SGI | Digital | ✔ | Ogni anno | Ogni anno |
| Erogazione, rilascio, non conformità del prodotto | 8.5–8.7 (9001) | SGQ | Digital | ✔ | ✔ | ✔ |
| Fornitori e servizi cloud | 8.4 (9001); A.5.19–A.5.23, A.6.6 | SGI | Amministrazione, CTO | ✔ | Ogni anno | Ogni anno |
| Monitoraggio, misurazione, audit, riesame | 9; A.5.35, A.5.36, A.8.34 | SGI | RSGI, Direzione | ✔ | ✔ | ✔ |
| Non conformità e miglioramento | 10 | SGI | RSGI, Direzione | ✔ | ✔ | ✔ |
| Gestione delle persone (prima, durante, dopo il rapporto) | A.5.10, A.6.1–A.6.7 | SGSI | HR | ✔ | ✔ | — |
| Controllo degli accessi e identità | A.5.15–A.5.18, A.8.2–A.8.5 | SGSI | CTO, IT esterno | ✔ | Ogni anno | Ogni anno |
| Gestione degli asset | A.5.9–A.5.11, A.5.14, A.7.8–A.7.10, A.7.13, A.8.1 | SGSI | CTO | ✔ | — | ✔ |
| Classificazione e protezione delle informazioni, privacy | A.5.12, A.5.13, A.5.33, A.5.34, A.8.10–A.8.12 | SGSI | RSGI, Referente Privacy | ✔ | ✔ | — |
| Configurazioni, patch, backup, crittografia | A.8.7–A.8.9, A.8.13, A.8.18, A.8.19, A.8.24 | SGSI | CTO, IT esterno | ✔ | — | ✔ |
| Sicurezza di sistemi e reti, monitoraggio e log | A.8.15, A.8.16, A.8.20–A.8.23 | SGSI | CTO, IT esterno | ✔ | ✔ | — |
| Minacce e vulnerabilità | A.5.7, A.8.8 | SGSI | CTO, RSGI | ✔ | ✔ | ✔ |
| Incidenti e data breach | A.5.24–A.5.28, A.6.8 | SGSI | CTO, Referente Privacy | ✔ | Ogni anno | Ogni anno |
| Continuità operativa | A.5.29, A.5.30, A.8.14 | SGSI | CTO, Direzione | ✔ | — | ✔ |
| Sicurezza fisica e ambientale | A.7.1–A.7.7 | SGSI | HR, CTO | ✔ | ✔ | — |
| Conformità legale e contrattuale | A.5.31, A.5.32 | SGSI | RSGI, Referente Privacy | ✔ | ✔ | ✔ |

Legenda: ✔ = verificato; «Ogni anno» = tema a rischio più alto,
verificato ogni anno; — = non previsto in quell'anno (verificato
nell'altro anno del ciclo).

## 4 Indipendenza degli auditor

Secondo [PR11.1](PR11.1%20-%20Audit%20Interno.md) §2.1 e §2.4 nessuno verifica il proprio lavoro. Poiché
RSGI è anche responsabile di Business Development e Innovation &
Research Projects e l'Amministratore Unico ricopre i ruoli di CTO e
CISO ([ALPO01.B](../01_POLITICA%20SISTEMA%20INTEGRATO/ALPO01.B%20-%20Mansionario.md), sez. 3), l'audit interno è affidato per intero a un
auditor esterno qualificato. Personale interno può affiancarlo solo su
aree di cui non è responsabile.

## 5 Rischi del programma (PR11.1 §2.5)

| Rischio | Misura |
| --- | --- |
| Tempo insufficiente prima dello stage 1 | Audit 2026 fissato entro fine novembre, Riesame della Direzione entro la prima settimana di dicembre |
| Auditor non disponibile o non qualificato | Incarico concordato con almeno 4 settimane di anticipo; verifica della qualifica ([PR11.1](PR11.1%20-%20Audit%20Interno.md) §2.4) |
| Evidenze non reperibili | Evidenze negli strumenti aziendali (repository, ClickUp, Workspace); RSGI prepara l'elenco dei documenti e degli accessi necessari prima dell'audit |
| Risultati non seguiti | Ogni rilievo diventa una non conformità o un'azione di miglioramento in [PR13.1](../10_GESTIONE%20NON%20CONFORMITA_%20E%20MIGLIORAMENTO/PR13.1%20-%20Gestione%20delle%20Non%20Conformit%C3%A0%20e%20Azioni%20di%20Miglioramento.md), verificata nel riesame |

## 6 Verifiche tecniche periodiche

Sostituiscono il vecchio piano MDPR11.1.C. Ogni verifica si registra
con un task ClickUp nella cartella SGI (data, esito, evidenze); i
rilievi diventano non conformità o azioni di miglioramento ([PR13.1](../10_GESTIONE%20NON%20CONFORMITA_%20E%20MIGLIORAMENTO/PR13.1%20-%20Gestione%20delle%20Non%20Conformit%C3%A0%20e%20Azioni%20di%20Miglioramento.md)).
Le verifiche sui sistemi in produzione si concordano con l'IT e si
fanno senza interrompere il servizio (A.8.34).

| Verifica | Frequenza | Chi | Riferimento |
| --- | --- | --- | --- |
| Utenze e diritti di accesso (Google Workspace, GitHub, ClickUp, Bitwarden, server) | Una volta l'anno | IT esterno, CTO | [PR16.1](../A_ACCESSI/PR16.1%20-%20Gestione%20degli%20Accessi.md); A.5.18 |
| Operato degli amministratori di sistema e conservazione dei loro log | Ogni anno | RSGI | Provv. Garante 27/11/2008; [MDPO29.A](../A_CONFORMITA_/MDPO29.A%20-%20Elenco%20AdS.md) |
| Prova di ripristino dei backup | Ogni 3 mesi | IT esterno | [PR21.1](../A_BACKUP%20%26%20RESTORE/PR21.1%20-%20Gestione%20dei%20Backup%20e%20Restore.md); [MDPR21.1.A](../A_BACKUP%20%26%20RESTORE/MDPR21.1.A%20-%20Piano%20di%20Restore.md); obiettivo 3 |
| Prova di continuità operativa: prova di ripristino del server ed esercitazione su uno scenario | Ogni anno | RSGI (esercitazione), System Administrator (ripristino) | [PR28.1](../A_CONTINUITA_%20OPERATIVA/PR28.1%20-%20Gestione%20della%20continuit%C3%A0%20operativa.md) §8; [MDPR21.1.A](../A_BACKUP%20%26%20RESTORE/MDPR21.1.A%20-%20Piano%20di%20Restore.md) |
| Aggiornamenti del server e vulnerabilità di server e dipendenze | Ogni 3 mesi | IT esterno | [PR32.1](../A_ASSET%20%26%20CONFIGURAZIONE/PR32.1%20-%20Gestione%20delle%20Configurazioni%20e%20dell%27Infrastruttura%20IT.md); [PR23.1](../A_MINACCE%20%26%20VULNERABILITA_/PR23.1%20-%20Gestione%20delle%20Minacce%20e%20delle%20Vulnerabilit%C3%A0%20Tecniche.md) |
| Scadenze di certificati e abbonamenti critici | Ogni mese | Amministrazione | A.5.9; A.8.24 |
| Portatili: requisiti di [REG01](../7_GESTIONE%20RISORSE/REG01%20-%20Regolamento%20sull%E2%80%99utilizzo%20degli%20strumenti%20aziendali.md) §3 | Ogni anno (gennaio) | Ogni persona; RSGI a campione | [REG01](../7_GESTIONE%20RISORSE/REG01%20-%20Regolamento%20sull%E2%80%99utilizzo%20degli%20strumenti%20aziendali.md) §3; [PR05.1](../7_GESTIONE%20RISORSE/PR05.1%20-%20Gestione%20del%20personale.md) |
| Presa visione e formazione | Ogni anno (gennaio) | RSGI | [PR05.1](../7_GESTIONE%20RISORSE/PR05.1%20-%20Gestione%20del%20personale.md); [MDPR06.1.C](../7_GESTIONE%20RISORSE/MDPR06.1.C%20-%20Piano%20della%20formazione_%5Baaaa%5D.md) |
| Valutazione dei fornitori critici | Ogni anno | Amministrazione, RSGI | [MDPR26.1.B](../A_FORNITORI/MDPR26.1.B%20-%20Elenco%20fornitori%20qualificati.md) §6 |
| Applicazione dei tempi di conservazione | Ogni anno | Referente Privacy | [MDPO15.A](../A_CLASSIFICAZIONE%20INFORMAZIONI/MDPO15.A%20-%20Data%20Retention%20informazioni%20aziendali.md) |
| Analisi di incidenti e non conformità | Prima del riesame | RSGI | [PR27.1](../A_EVENTI%20%26%20INCIDENTI/PR27.1%20-%20Gestione%20Incidenti%20e%20Data%20Breach.md); [PR13.1](../10_GESTIONE%20NON%20CONFORMITA_%20E%20MIGLIORAMENTO/PR13.1%20-%20Gestione%20delle%20Non%20Conformit%C3%A0%20e%20Azioni%20di%20Miglioramento.md) |
| Inventario degli asset e analisi dei rischi | Ogni anno, prima del riesame | RSGI con Nextage | [PR33.1](../6.1_ANALISI%20DEI%20RISCHI/PR33.1%20-%20Processo%20Analisi%20del%20Rischio%20e%20Trattamento.md) |

