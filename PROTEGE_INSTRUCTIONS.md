# Guida all'uso con Protégé

Questa guida spiega come aprire, esplorare ed eseguire il reasoning sull'ontologia `software_supply_chain_onto.ttl` utilizzando **Protégé**.

## 1. Apertura dell'Ontologia
1. Apri **Protégé**.
2. Vai su **File > Open...**.
3. Naviga nella cartella del progetto e seleziona il file:
   `ontology/software_supply_chain_onto.ttl`
4. Clicca su **Open**.

## 2. Esplorazione
- **Classes**: Nella tab "Entities" > "Classes", vedrai la gerarchia (es. `SoftwareComponent`, `HighComplexityComponent`, `Project`, ecc.).
- **Individuals**: Nella tab "Individuals", vedrai le istanze create (es. `ProjectX`, `ComponentA`).

## 3. Visualizzazione delle Regole SWRL
Per vedere le regole SWRL (es. `HighComplexityRule`):
1. Vai nel menu **Window > Tabs > SWRLTab**.
2. Se non è presente, potrebbe essere necessario abilitarlo via **File > Preferences > Plugins** (ma solitamente è incluso).
3. Una volta aperta la tab SWRL, vedrai le regole definite per l'inferenza.

## 4. Esecuzione del Reasoner
L'ontologia include già le "inferenze" materializzate come fatti statici per funzionare con lo script Python. Tuttavia, puoi verificare che il reasoner di Protégé arrivi alle stesse conclusioni.

1. Vai nel menu **Reasoner** e seleziona un reasoner (es. **HermiT** o **Pellet**).
2. Clicca su **Reasoner > Start reasoner**.
3. Una volta completato (vedrai delle barre gialle/evidenziate), esplora le classi.
4. Esempio: Seleziona l'istanza `ProjectX`. Vedrai che oltre a `Project`, è classificato (spesso in giallo/evidenziato) come `CompromisedSupplyChain` e `LicenseConflict`.

## Nota sulle Inferenze
Poiché il file TTL contiene già le inferenze salvate (per il supporto a Python/RDFLib senza reasoner esterno), potresti vedere queste classificazioni come "asserted" (fatti normali).
Per testare *veramente* il reasoner:
1. Seleziona `ProjectX`.
2. Nella vista "Types", rimuovi manualmente `CompromisedSupplyChain`.
3. Avvia il Reasoner.
4. Vedrai riapparire `CompromisedSupplyChain` (spesso con sfondo giallo), confermando che la regola SWRL ha funzionato.
