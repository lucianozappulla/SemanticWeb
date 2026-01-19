# 🔐 Software Supply Chain Security Ontology

## 📋 Indice

1. [Panoramica](#panoramica)
2. [Struttura del Progetto](#struttura-del-progetto)
3. [File dell'Ontologia](#file-dellontologia)
4. [Script Python](#script-python)
5. [Come Usare il Progetto](#come-usare-il-progetto)
6. [Regole di Inferenza](#regole-di-inferenza)
7. [Query SPARQL](#query-sparql)
8. [Requisiti](#requisiti)

---

## 📖 Panoramica

**Software Supply Chain Security Ontology** è un'ontologia OWL nel dominio della sicurezza della supply chain software che modella le relazioni tra progetti, componenti software, dipendenze, fornitori, licenze e vulnerabilità.

### Obiettivi del Progetto

- 🎯 Modellare la complessità della supply chain software moderna
- 🔍 Identificare automaticamente rischi di sicurezza e conflitti di licenza
- 📊 Fornire una base di conoscenza interrogabile per analisi di sicurezza
- 🤖 Utilizzare reasoner OWL per inferenze automatiche

### Tecnologie Utilizzate

- **OWL 2** - Web Ontology Language per la definizione delle classi e proprietà
- **SWRL** - Semantic Web Rule Language per regole di inferenza avanzate
- **SPARQL** - Query language per interrogare la base di conoscenza
- **Python + owlready2** - Per popolamento automatico e testing
- **Protégé** - Editor visuale per ontologie

---

## 📁 Struttura del Progetto

```
software_supply_chain/
├── ontology/
│   ├── software_supply_chain_onto.ttl          # Ontologia principale (TBox + ABox)
│   ├── software_supply_chain_populated.owl     # Dopo popolamento automatico
│   └── software_supply_chain_inferred.owl      # Dopo applicazione regole SWRL
├── scripts/
│   ├── populate.py                             # Genera dati di test
│   ├── apply_rules.py                          # Applica regole SWRL manualmente
│   └── test_queries.py                         # Query SPARQL di validazione
├── README.md                                    # Questa documentazione
└── requirements.txt                             # Dipendenze Python
```

---

## 🗂️ File dell'Ontologia

### `software_supply_chain_onto.ttl`

**Tipo:** Ontologia OWL principale (formato Turtle)  
**Descrizione:** File principale dell'ontologia contenente:

- **TBox (Terminological Box):**
  - Classi: `Project`, `SoftwareComponent`, `Dependency`, `Supplier`, `License`, `SupplyChainVulnerability`
  - Classi inferite: `HighComplexityComponent`, `UntrustedDependency`, `LicenseConflict`, `CompromisedSupplyChain`
  - Proprietà oggetto: `hasDependency`, `providedBy`, `usesLicense`, `hasVulnerability`, `partOfProject`
  - Proprietà dati: `hasName`, `hasVersion`, `hasTransitiveDependencyCount`, `isVerifiedSupplier`, `isProprietaryProject`
  - **OWL Equivalences:** Definizioni OWL 2 per inferenze automatiche
  - **SWRL Rules:** Regole rappresentate in formato SWRL

- **ABox (Assertional Box):**
  - Esempi di progetti (ProjectX, ProjectY, Project1-5)
  - Componenti software con dipendenze
  - Fornitori verificati e non verificati
  - Licenze (GPL, MIT, Proprietary, ecc.)
  - Vulnerabilità note

### `software_supply_chain_populated.owl`

**Tipo:** Ontologia popolata con dati di test  
**Generato da:** `scripts/populate.py`  
**Descrizione:** Versione dell'ontologia con dati generati automaticamente:
- 10 fornitori (70% verificati, 30% non verificati)
- 10 vulnerabilità comuni
- 7 tipi di licenze
- 18 dipendenze (20% vulnerabili)
- 12 progetti (40% proprietari, 60% open source)
- 24-48 componenti software con relazioni realistiche

### `software_supply_chain_inferred.owl`

**Tipo:** Ontologia con inferenze applicate  
**Generato da:** `scripts/apply_rules.py` o Protégé Reasoner  
**Descrizione:** Ontologia dopo l'applicazione delle regole SWRL, contenente tutte le classificazioni inferite.

---

## 🐍 Script Python

### `scripts/populate.py`

**Scopo:** Popolare automaticamente l'ontologia con dati di test realistici

**Cosa fa:**
1. Carica `software_supply_chain_onto.ttl`
2. Crea 10 fornitori con diversi livelli di affidabilità
3. Crea 10 vulnerabilità comuni nella supply chain
4. Crea 7 licenze software (MIT, GPL, Apache, Proprietary, ecc.)
5. Crea 18 dipendenze con fornitori e vulnerabilità assegnate
6. Crea 12 progetti (mix proprietari/open source)
7. Crea 2-4 componenti per progetto con:
   - Licenze appropriate
   - 1-5 dipendenze ciascuno
   - Conteggio dipendenze transitive (5-150)
8. Salva tutto in `software_supply_chain_populated.owl`

**Come usarlo:**
```bash
cd scripts
python populate.py
```

**Output:**
```
📦 POPOLAMENTO SOFTWARE SUPPLY CHAIN ONTOLOGY
🏗️  FASE 1: Creazione Fornitori
  ✓ Verified Apache Foundation
  ✗ Unverified Unknown Source
  ...
✅ 10 fornitori creati

🔒 FASE 2: Creazione Vulnerabilità
  🔴 SQL Injection
  🔴 XSS Attack
  ...
✅ 10 vulnerabilità create

💾 Ontologia popolata salvata come 'software_supply_chain_populated.owl'
```

---

### `scripts/apply_rules.py`

**Scopo:** Applicare manualmente le regole SWRL all'ontologia

**Cosa fa:**
1. Carica `software_supply_chain_populated.owl`
2. Applica **Regola 1** (HighComplexityComponent): Classifica componenti con >50 dipendenze
3. Applica **Regola 2** (UntrustedDependency): Identifica dipendenze da fornitori non verificati
4. Applica **Regola 3** (LicenseConflict): Trova progetti proprietari con componenti GPL
5. Applica **Regola 4** (CompromisedSupplyChain): Identifica progetti con dipendenze vulnerabili
6. Salva risultati in `software_supply_chain_inferred.owl`
7. Stampa report dettagliato

**Come usarlo:**
```bash
cd scripts
python apply_rules.py
```

**Output:**
```
🔧 APPLICAZIONE REGOLE SWRL
📏 REGOLA 1: HighComplexityComponent
  ✅ AuthComponent (120 deps) → HighComplexityComponent
  ✅ DatabaseComponent (85 deps) → HighComplexityComponent
📊 2 componenti classificati come HighComplexity

🔓 REGOLA 2: UntrustedDependency
  ⚠️  lodash (da Unknown Source) → UntrustedDependency
📊 3 dipendenze classificate come Untrusted

✅ TUTTE LE REGOLE SWRL APPLICATE CON SUCCESSO!
```

---

### `scripts/test_queries.py`

**Scopo:** Testare l'ontologia con query SPARQL per validare le inferenze

**Cosa fa:**
Esegue 10 query SPARQL complete:

1. **Query 1** - Trova componenti ad alta complessità (>50 dipendenze)
2. **Query 2** - Trova dipendenze non affidabili (da fornitori non verificati)
3. **Query 3** - Trova progetti con conflitti di licenza (proprietari + GPL)
4. **Query 4** - Trova supply chain compromesse (con vulnerabilità)
5. **Query 5** - Lista tutti i progetti e il loro tipo
6. **Query 6** - Mostra componenti e le loro dipendenze
7. **Query 7** - Statistiche complessità componenti
8. **Query 8** - Fornitori e loro affidabilità
9. **Query 9** - Vulnerabilità nella supply chain
10. **Query 10** - Analisi licenze per progetto

**Come usarlo:**
```bash
cd scripts
python test_queries.py
```

**Output:**
```
🔍 TEST SPARQL - SOFTWARE SUPPLY CHAIN ONTOLOGY
📊 QUERY 1: Componenti ad Alta Complessità
✅ Trovati 3 risultati:
  1. AuthComponent_1_1 | AuthComponent | 120
  2. DatabaseComponent_2_1 | DatabaseComponent | 85
  3. APIComponent_3_2 | APIComponent | 67

📊 STATISTICHE ONTOLOGIA
  - Progetti:                12
  - Componenti Software:     36
  - HighComplexityComponent: 3
  - LicenseConflict:         2
  - CompromisedSupplyChain:  4
```

---

## 🚀 Come Usare il Progetto

### Requisiti

1. **Python 3.8+**
2. **owlready2** - Libreria Python per OWL
3. **Protégé 5.5+** - Editor ontologie (opzionale ma consigliato)
4. **Java 11+** - Per reasoner in Protégé (opzionale)

### Setup Iniziale

```bash
# 1. Installa dipendenze Python
pip install -r requirements.txt

# Oppure manualmente
pip install owlready2
```

### Workflow Completo

#### **Opzione A: Workflow Automatizzato (Consigliato)**

```bash
# Passo 1: Popola l'ontologia con dati di test
cd scripts
python populate.py

# Passo 2: Applica regole SWRL
python apply_rules.py

# Passo 3: Testa con query SPARQL
python test_queries.py
```

**Output:** `software_supply_chain_inferred.owl` con tutte le inferenze

---

#### **Opzione B: Workflow con Protégé (Per Visualizzazione)**

```bash
# Passo 1: Popola l'ontologia
cd scripts
python populate.py
```

Poi in Protégé:
1. Apri `ontology/software_supply_chain_populated.owl`
2. Vai su **Reasoner → Start Reasoner** (seleziona HermiT o Pellet)
3. Vai su **Reasoner → Synchronize Reasoner**
4. Visualizza le inferenze:
   - Clicca su **Individuals (Inferred)** nel tab Individuals
   - Seleziona classi come `HighComplexityComponent`, `LicenseConflict`
5. Salva l'ontologia con le inferenze

Infine:
```bash
# Testa con SPARQL
python test_queries.py
```

---

#### **Opzione C: Solo Ontologia Originale (Senza Popolamento)**

Se vuoi lavorare solo con i dati di esempio già presenti:

1. Apri `ontology/software_supply_chain_onto.ttl` in Protégé
2. Avvia il reasoner
3. Esplora le inferenze sui progetti di esempio (ProjectX, Project1-5)

---

## 🧠 Regole di Inferenza

### Regola 1: High Complexity Component

**SWRL:**
```
SoftwareComponent(?c) ∧ hasTransitiveDependencyCount(?c, ?n) ∧ greaterThan(?n, 50)
→ HighComplexityComponent(?c)
```

**OWL Equivalent:**
```turtle
:HighComplexityComponent owl:equivalentClass [
    owl:intersectionOf (
        :SoftwareComponent
        [ owl:onProperty :hasTransitiveDependencyCount ;
          owl:someValuesFrom [ owl:onDatatype xsd:integer ;
                               owl:withRestrictions ( [ xsd:minExclusive 50 ] ) ]
        ]
    )
]
```

**Significato:** Un componente con più di 50 dipendenze transitive è considerato ad alta complessità.

---

### Regola 2: Untrusted Dependency

**SWRL:**
```
Dependency(?d) ∧ providedBy(?d, ?s) ∧ Supplier(?s) ∧ isVerifiedSupplier(?s, false)
→ UntrustedDependency(?d)
```

**OWL Equivalent:**
```turtle
:UntrustedDependency owl:equivalentClass [
    owl:intersectionOf (
        :Dependency
        [ owl:onProperty :providedBy ;
          owl:someValuesFrom [
              owl:intersectionOf (
                  :Supplier
                  [ owl:onProperty :isVerifiedSupplier ;
                    owl:hasValue "false"^^xsd:boolean ]
              )
          ]
        ]
    )
]
```

**Significato:** Una dipendenza fornita da un fornitore non verificato è considerata non affidabile.

---

### Regola 3: License Conflict

**SWRL:**
```
Project(?p) ∧ isProprietaryProject(?p, true) ∧ partOfProject(?c, ?p) 
∧ SoftwareComponent(?c) ∧ usesLicense(?c, ?l) ∧ hasName(?l, "GPL")
→ LicenseConflict(?p)
```

**OWL Equivalent:**
```turtle
:LicenseConflict owl:equivalentClass [
    owl:intersectionOf (
        :Project
        [ owl:onProperty :isProprietaryProject ;
          owl:hasValue "true"^^xsd:boolean ]
        [ owl:onProperty [ owl:inverseOf :partOfProject ] ;
          owl:someValuesFrom [
              owl:intersectionOf (
                  :SoftwareComponent
                  [ owl:onProperty :usesLicense ;
                    owl:hasValue :GPL ]
              )
          ]
        ]
    )
]
```

**Significato:** Un progetto proprietario che usa componenti con licenza GPL ha un conflitto legale.

---

### Regola 4: Compromised Supply Chain

**SWRL:**
```
Project(?p) ∧ partOfProject(?c, ?p) ∧ hasDependency(?c, ?d) 
∧ Dependency(?d) ∧ hasVulnerability(?d, ?v) ∧ SupplyChainVulnerability(?v)
→ CompromisedSupplyChain(?p)
```

**OWL Equivalent:**
```turtle
:CompromisedSupplyChain owl:equivalentClass [
    owl:intersectionOf (
        :Project
        [ owl:onProperty [ owl:inverseOf :partOfProject ] ;
          owl:someValuesFrom [
              owl:intersectionOf (
                  :SoftwareComponent
                  [ owl:onProperty :hasDependency ;
                    owl:someValuesFrom [
                        owl:intersectionOf (
                            :Dependency
                            [ owl:onProperty :hasVulnerability ;
                              owl:someValuesFrom :SupplyChainVulnerability ]
                        )
                    ]
                  ]
              )
          ]
        ]
    )
]
```

**Significato:** Un progetto con dipendenze che hanno vulnerabilità note ha una supply chain compromessa.

---

## 🔍 Query SPARQL

### Esempio 1: Trova Progetti a Rischio

```sparql
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>

SELECT ?project ?name WHERE {
    ?project rdf:type :CompromisedSupplyChain .
    ?project :hasName ?name .
}
```

### Esempio 2: Analisi Complessità

```sparql
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>

SELECT ?component ?name ?count WHERE {
    ?component :hasTransitiveDependencyCount ?count .
    ?component :hasName ?name .
    FILTER (?count > 50)
}
ORDER BY DESC(?count)
```

### Esempio 3: Audit Licenze

```sparql
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>

SELECT ?project ?license WHERE {
    ?project rdf:type :LicenseConflict .
    ?component :partOfProject ?project .
    ?component :usesLicense ?license .
}
```

---

## 📊 Esempi di Utilizzo

### Scenario 1: Audit di Sicurezza

```bash
# Genera dati di test
python scripts/populate.py

# Applica regole di sicurezza
python scripts/apply_rules.py

# Identifica progetti a rischio
python scripts/test_queries.py
```

**Risultato:** Lista di progetti con supply chain compromessa e vulnerabilità specifiche.

---

### Scenario 2: Compliance Licenze

```bash
# Apri in Protégé
# Avvia reasoner
# Cerca istanze di LicenseConflict
```

**Risultato:** Progetti proprietari che violano licenze GPL.

---

### Scenario 3: Analisi Complessità

```bash
# Esegui query SPARQL
python scripts/test_queries.py
```

**Risultato:** Componenti ordinati per complessità (numero dipendenze).

---

## 🎓 Concetti Chiave

### TBox (Terminological Box)
Definisce la **struttura** dell'ontologia:
- Classi e gerarchie
- Proprietà e domini/range
- Assiomi e restrizioni

### ABox (Assertional Box)
Contiene i **dati** concreti:
- Individui (istanze delle classi)
- Valori delle proprietà
- Asserzioni di appartenenza

### Reasoner
Motore di inferenza che:
- Calcola classificazioni automatiche
- Verifica consistenza
- Risponde a query complesse

### SWRL vs OWL
- **OWL:** Espressivo ma limitato (no confronti numerici complessi)
- **SWRL:** Più potente ma richiede reasoner specifici o script Python

---

## 🤝 Contributi

Questo progetto è stato creato come parte di un corso di Semantic Web. Sentiti libero di:
- Estendere l'ontologia con nuove classi
- Aggiungere regole SWRL più complesse
- Creare nuove query SPARQL
- Migliorare gli script Python

---

## 📚 Risorse

- [OWL 2 Web Ontology Language](https://www.w3.org/TR/owl2-overview/)
- [SWRL: A Semantic Web Rule Language](https://www.w3.org/Submission/SWRL/)
- [SPARQL Query Language](https://www.w3.org/TR/sparql11-query/)
- [Owlready2 Documentation](https://owlready2.readthedocs.io/)
- [Protégé](https://protege.stanford.edu/)

---

## 📝 Licenza

Progetto educativo - Università degli Studi di Catania

---

## ✨ Autore

Creato per il corso di Semantic Web  
Università degli Studi di Catania  
Anno Accademico 2025/2026
