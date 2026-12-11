# ALPR18.1.A - Pianta della sede e infrastruttura ICT

**Allegato a [PR18.1](PR18.1%20-%20Gestione%20sicurezza%20fisica%20e%20ambientale.md) - Gestione sicurezza fisica e ambientale**

### Revisioni

| **Rev.** | **Data** | **Descrizione** | **Redatto** | **Approvato** | **Classificazione** |
| --- | --- | --- | --- | --- | --- |
| 0.0 | 10/12/2026 | Prima stesura | RSGI | — | Interno |
| 1.0 | 10/12/2026 | Emissione | RSGI | CEO | Interno |

## 1 Scopo

Questo documento mostra la sede di Vectorlab e la sua infrastruttura ICT: il perimetro fisico, gli accessi, le aree, i presidi e i collegamenti di rete. Serve per i controlli 7.1, 7.2 e 7.8 della SoA.

## 2 Sede

- Indirizzo: Piazza Borgo Pila 39/22, 16129 Genova.
- L'ufficio è un appartamento in uno stabile condiviso. La porta dell'appartamento è l'unico accesso in entrata e in uscita.
- L'apertura avviene solo con chiavi, assegnate con [MDPR05.1.V](../7_GESTIONE%20RISORSE/MDPR05.1.V%20-%20Modulo_consegna_riconsegna_HW_utenze.md).

## 3 Pianta

![Pianta dell'ufficio Vectorlab](pianta-ufficio-vectorlab.svg)

La pianta è ridisegnata da uno schizzo a mano e non è in scala.

In sede ci sono 7 postazioni: 6 nell'open space e 1 nell'ufficio / sala riunioni.

## 4 Perimetro e aree

| Area | Chi accede | Protezioni |
| --- | --- | --- |
| Open space | Personale presente in sede; ospiti e manutentori solo accompagnati | Porta d'ingresso con chiave; controllo visivo dell'Amministrazione |
| Ufficio / sala riunioni | Personale autorizzato; terze parti solo accompagnate | Separato dall'open space da parete vetrata con porta; mobile chiuso a chiave |
| Antibagno e WC | Personale e ospiti | — |

L'unica terza parte che entra quando in ufficio non c'è nessuno è l'azienda delle pulizie. Ha firmato l'accordo di riservatezza [ALPR26.1.B.3](../A_FORNITORI/ALPR26.1.B.3%20-%20Accordo%20di%20Riservatezza%20con%20le%20Terze%20Parti.md) ed è seguita dall'Amministrazione ([PR18.1](PR18.1%20-%20Gestione%20sicurezza%20fisica%20e%20ambientale.md)).

Per arrivare all'ufficio si passano tre livelli di protezione:

1. la portineria dello stabile, al piano terra;
2. una porta del palazzo con codice numerico, prima del corridoio che porta all'ufficio;
3. la porta dell'ufficio, che si apre solo con chiave.

Il perimetro di sicurezza di Vectorlab è dato dai muri perimetrali dell'appartamento, dalle finestre e dalla porta d'ingresso. Portineria e porta con codice sono gestite dallo stabile, non da Vectorlab.

## 5 Presidi

| Presidio | Posizione |
| --- | --- |
| Quadro elettrico | Accanto all'ingresso |
| Estintore | Open space, angolo verso i bagni |
| Cassetta di primo soccorso | Open space, nel mobile lungo la parete vetrata |
| Mobile chiuso a chiave (archivio) | Ufficio / sala riunioni, lungo la parete vetrata |
| Bacheca emergenze ([MDPR18.1.G](MDPR18.1.G%20-%20Contatti%20di%20emergenza.md)) | Prevista entro il 15/01/2027 |
| Sensore di movimento | Previsto entro il 15/01/2027 (azione T36) |

## 6 Infrastruttura ICT

### 6.1 Ufficio

| Dispositivo | Posizione | A cosa serve | Gestito da |
| --- | --- | --- | --- |
| Router con firewall integrato e Wi-Fi, modello FGA2130FWB (indicato come «Modem» nella pianta) | Open space, sulla scrivania lungo la parete finestrata | Collegamento a Internet, firewall e Wi-Fi dell'ufficio | System Administrator |
| Portatili | Uno per persona | Lavoro quotidiano; dischi cifrati con BitLocker | Ogni persona ([REG01](../7_GESTIONE%20RISORSE/REG01%20-%20Regolamento%20sull%E2%80%99utilizzo%20degli%20strumenti%20aziendali.md) §3) |

Non esiste una rete per gli ospiti ([PR32.1](../A_ASSET%20%26%20CONFIGURAZIONE/PR32.1%20-%20Gestione%20delle%20Configurazioni%20e%20dell'Infrastruttura%20IT.md) §10).

### 6.2 Collegamenti

Internet (provider) → router con firewall integrato e Wi-Fi → portatili.

In ufficio c'è un solo apparato di rete: non ci sono switch né firewall separati.

### 6.3 Fuori sede

| Componente | Dove | Note |
| --- | --- | --- |
| Server dedicato | Aruba (data center del fornitore) | Aperte solo le porte 22, 80 e 443 (firewall ufw); accesso SSH solo dalla pipeline CI con Ansible |
| Servizi cloud | Google Workspace, GitHub, ClickUp, Bitwarden | Accesso con MFA obbligatoria |

## 7 Aggiornamento

RSGI aggiorna questo documento quando cambiano la sede, le aree o i dispositivi di rete, e lo verifica ogni anno prima dell'analisi dei rischi.
