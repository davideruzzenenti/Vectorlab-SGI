# MDPR28.1.A - BIA_Business Impact Analysis (27001)

### Revisioni

| **Rev.** | **Data**   | **Descrizione** | **Redatto** | **Approvato** | **Classificazione** |
| -------- | ---------- | --------------- | ----------- | ------------- | ------------------- |
| 0.0 | 23/11/2026 | Bozza per audit interno | RSGI | — | Interno |
| 1.0 | 30/11/2026 | Emissione | RSGI | CEO | Interno |

> **Tipo di documento:** Registro. Si aggiorna direttamente in questo file una volta l'anno. Lo aggiorna RSGI; le decisioni sui servizi le prende l'Amministratore Unico.

## 1 Scopo e metodo

La BIA (analisi dell'impatto di un'interruzione) valuta **quanto danno fa
a Vectorlab il blocco di ogni processo** e **come cresce il danno con la
durata** del blocco. Da qui ricava entro quando ogni processo deve
ripartire e quali servizi IT servono per farlo ripartire. Risponde a
ISO/IEC 27001 A.5.29 (Sicurezza delle informazioni durante
un'interruzione) e A.5.30 (Preparazione dell'ICT per la continuità
operativa) e alimenta la valutazione dei rischi ([PR33.1](../6.1_ANALISI%20DEI%20RISCHI/PR33.1%20-%20Processo%20Analisi%20del%20Rischio%20e%20Trattamento.md)).
Gli scenari e i piani per ripartire sono in [PR28.1](PR28.1%20-%20Gestione%20della%20continuit%C3%A0%20operativa.md) §6.

## 2 Dati della BIA

| Voce | Contenuto |
| --- | --- |
| Ambito | Processi della mappa [ALPO02.A](../4_CONTESTO/ALPO02.A%20-%20Contesto%20e%20Processi.md) e servizi e strumenti usati da Vectorlab nel campo di applicazione del SGI ([PO02](../4_CONTESTO/PO02%20-%20Gestione%20del%20Contesto.md) §4) |
| Data di compilazione | 11/11/2026; aggiornata il 02/12/2026 (impatto per processo e per durata) |
| Redattore | RSGI |
| Decisione | Amministratore Unico |
| Prossima revisione | Prima del Riesame della Direzione 2027, o prima se cambiano servizi o modo di lavorare |

## 3 Scala di impatto

Per ogni durata del blocco si dà un voto da 0 a 3. Si sceglie il voto
più alto tra i tre criteri.

- **0 – Nessuno:** nessun effetto sui clienti, nessun costo, nessun effetto legale.
- **1 – Basso:**
    - Clienti: nessun effetto visibile, solo rallentamento interno.
    - Economico: costo trascurabile.
    - Legale e dati: nessun effetto.
- **2 – Medio:**
    - Clienti: ritardo che il cliente nota, senza mancare una scadenza concordata.
    - Economico: costo o mancato ricavo limitato (es. giornate non fatturabili).
    - Legale e dati: scadenza fiscale o amministrativa a rischio.
- **3 – Alto:**
    - Clienti: scadenza contrattuale mancata o servizio al cliente fermo.
    - Economico: penali, perdita di un contratto.
    - Legale e dati: perdita di dati non recuperabile, violazione di dati personali, obbligo di legge non rispettato.

**Ripartire entro** = la prima durata in cui il voto arriva a 2. Prima di
quel tempo il processo deve essere ripartito.

## 4 Impatto per processo e per durata

Processi dalla mappa [ALPO02.A](../4_CONTESTO/ALPO02.A%20-%20Contesto%20e%20Processi.md). Voti per un blocco di 4 ore / 1 giorno / 3 giorni / 1 settimana.

| Processo | 4 ore | 1 giorno | 3 giorni | 1 settimana | Ripartire entro |
| --- | --- | --- | --- | --- | --- |
| Commessa (consulenza e sviluppo per i clienti) | 1 | 1 | 2 | 3 | **3 giorni** |
| Commerciale (lead, offerte) | 0 | 1 | 1 | 2 | **1 settimana** |
| Amministrazione e personale (fatture, pagamenti, stipendi) | 0 | 0 | 1 | 2 | **1 settimana** |
| Infrastruttura IT interna (automazioni n8n, siti web) | 0 | 1 | 1 | 2 | **1 settimana** |
| Sistema di gestione e documenti | 0 | 0 | 0 | 1 | oltre 1 settimana |

Servizi da cui dipende ogni processo:

- **Commessa:** portatili, internet, strumenti del cliente, Bitwarden, Google Workspace, GitHub vectorlab-cg.
- **Commerciale:** Google Workspace, ClickUp (CRM).
- **Amministrazione e personale:** Google Workspace, ClickUp, commercialista, banca.
- **Infrastruttura IT interna:** server Aruba.
- **Sistema di gestione e documenti:** GitHub vectorlab-cg, Google Drive.

## 5 Servizi IT: entro quando devono tornare disponibili

Ogni servizio prende il tempo più stretto tra i processi che ne
dipendono. In ogni caso la Direzione ha deciso che **tutti i servizi
devono tornare disponibili entro 3 giorni**, anche quando i processi
permetterebbero di più.

| Servizio | Serve entro | Chi lo ripristina | Scenario ([PR28.1](PR28.1%20-%20Gestione%20della%20continuit%C3%A0%20operativa.md) §6) |
| --- | --- | --- | --- |
| Portatile di uno sviluppatore | 3 giorni | Amministrazione con il System Administrator | S1 |
| Connessione internet / ufficio | 3 giorni | ognuno (lavoro da casa) | S5 |
| Bitwarden (bitwarden.eu) | 3 giorni | fornitore | S4 |
| Google Workspace | 3 giorni | fornitore | S3 |
| GitHub vectorlab-cg | 3 giorni | fornitore | S3 |
| ClickUp | 3 giorni | fornitore | S3 |
| Server dedicato Aruba (n8n, siti) | 3 giorni | System Administrator | S2 |

Decisioni dell'Amministratore Unico:

- **Servizi in cloud** (Google, GitHub, ClickUp, Bitwarden): Vectorlab non
  può accorciare i tempi del fornitore. Il rischio di un'interruzione
  lunga è **accettato**; il piano punta a continuare il lavoro con altri
  mezzi (scenari S3, S4).
- **Server Aruba**: **trattato** (decisione del 17/11/2026) con copia
  completa del server e prova di ripristino una volta l'anno
  ([PR21.1](../A_BACKUP%20%26%20RESTORE/PR21.1%20-%20Gestione%20dei%20Backup%20e%20Restore.md), [PR28.1](PR28.1%20-%20Gestione%20della%20continuit%C3%A0%20operativa.md) §8). Copie in attivazione: data da
  confermare con il System Administrator; prima prova entro il 15/12/2026.
- **Portatile e ufficio**: **rischio accettato**, perché si lavora su un
  altro portatile, sulla macchina del cliente o da casa (scenari S1, S5).
- Un'interruzione reale si gestisce secondo [PR28.1](PR28.1%20-%20Gestione%20della%20continuit%C3%A0%20operativa.md) §7, si registra
  nella lista ClickUp «Non conformità e miglioramento» ([PR13.1](../10_GESTIONE%20NON%20CONFORMITA_%20E%20MIGLIORAMENTO/PR13.1%20-%20Gestione%20delle%20Non%20Conformit%C3%A0%20e%20Azioni%20di%20Miglioramento.md)) e si
  riesamina qui alla revisione successiva.
- I rischi accettati sono riportati nel Riesame della Direzione ([PR12.1](../9.3_RIESAME%20DIREZIONE/PR12.1%20-%20Riesame%20della%20Direzione.md)).

## 6 Approvazione

L'accettazione dei rischi del §5 è approvata dall'Amministratore Unico
nell'approvazione dei documenti di fine stage 1 (mail di conferma
archiviata in B_REGISTRAZIONI). L'aggiornamento del 02/12/2026
(impatto per processo e tempi di ripristino) è approvato con
l'approvazione di questa revisione del documento.
