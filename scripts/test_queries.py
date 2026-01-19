#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script di Testing SPARQL per Software Supply Chain Ontology
Esegue query per validare le inferenze del reasoner
"""

import sys
import os

# Fix encoding per Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

from owlready2 import *
import owlready2

# Configurazione
script_dir = os.path.dirname(os.path.abspath(__file__))

# Prova a caricare il file con inferenze, altrimenti usa il popolato
try:
    onto_file = os.path.join(script_dir, "..", "ontology", "software_supply_chain_inferred.owl")
    onto_file = os.path.abspath(onto_file)
    onto = get_ontology(f"file://{onto_file}").load()
    print(f"Caricato: software_supply_chain_inferred.owl")
except:
    onto_file = os.path.join(script_dir, "..", "ontology", "software_supply_chain_populated.owl")
    onto_file = os.path.abspath(onto_file)
    onto = get_ontology(f"file://{onto_file}").load()
    print(f"Caricato: software_supply_chain_populated.owl")

print("=" * 80)
print(" 🔍 TEST SPARQL - SOFTWARE SUPPLY CHAIN ONTOLOGY")
print("=" * 80)

# Namespace
NS = onto.get_namespace("http://example.org/SoftwareSupplyChainOnto#")

def execute_query(query_name, query, description):
    """Esegue una query SPARQL e stampa i risultati"""
    print(f"\n{'=' * 80}")
    print(f" 📊 {query_name}")
    print(f"{'=' * 80}")
    print(f"📝 {description}\n")
    print(f"SPARQL Query:")
    print(f"{'-' * 80}")
    print(query)
    print(f"{'-' * 80}\n")
    
    try:
        results = list(default_world.sparql(query))
        
        if results:
            print(f"✅ Trovati {len(results)} risultati:\n")
            for i, row in enumerate(results, 1):
                print(f"  {i}. {' | '.join(str(item) for item in row)}")
        else:
            print("⚠️  Nessun risultato trovato")
    except Exception as e:
        print(f"❌ Errore nell'esecuzione della query: {e}")
    
    print()

# ============================================================================
# QUERY 1: Componenti ad Alta Complessità
# ============================================================================
query1 = """
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?component ?name ?count
WHERE {
    ?component rdf:type :HighComplexityComponent .
    ?component :hasName ?name .
    ?component :hasTransitiveDependencyCount ?count .
}
ORDER BY DESC(?count)
"""

execute_query(
    "QUERY 1: Componenti ad Alta Complessità",
    query1,
    "Trova tutti i componenti classificati come HighComplexityComponent (>50 dipendenze)"
)

# ============================================================================
# QUERY 2: Dipendenze Non Affidabili
# ============================================================================
query2 = """
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?dependency ?depName ?supplier ?supplierName
WHERE {
    ?dependency rdf:type :UntrustedDependency .
    ?dependency :hasName ?depName .
    ?dependency :providedBy ?supplier .
    ?supplier :hasName ?supplierName .
}
"""

execute_query(
    "QUERY 2: Dipendenze Non Affidabili",
    query2,
    "Trova tutte le dipendenze classificate come UntrustedDependency (da fornitori non verificati)"
)

# ============================================================================
# QUERY 3: Progetti con Conflitti di Licenza
# ============================================================================
query3 = """
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?project ?projectName ?component ?license
WHERE {
    ?project rdf:type :LicenseConflict .
    ?project :hasName ?projectName .
    ?component :partOfProject ?project .
    ?component :usesLicense ?license .
    ?license :hasName "GPL" .
}
"""

execute_query(
    "QUERY 3: Progetti con Conflitti di Licenza",
    query3,
    "Trova progetti proprietari che usano componenti con licenza GPL (conflitto legale)"
)

# ============================================================================
# QUERY 4: Supply Chain Compromesse
# ============================================================================
query4 = """
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?project ?projectName ?component ?dependency ?vulnerability
WHERE {
    ?project rdf:type :CompromisedSupplyChain .
    ?project :hasName ?projectName .
    ?component :partOfProject ?project .
    ?component :hasDependency ?dependency .
    ?dependency :hasVulnerability ?vulnerability .
}
"""

execute_query(
    "QUERY 4: Supply Chain Compromesse",
    query4,
    "Trova progetti con dipendenze vulnerabili (supply chain compromessa)"
)

# ============================================================================
# QUERY 5: Tutti i Progetti e il Loro Stato
# ============================================================================
query5 = """
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?project ?name ?isProprietary
WHERE {
    ?project rdf:type :Project .
    ?project :hasName ?name .
    ?project :isProprietaryProject ?isProprietary .
}
ORDER BY ?name
"""

execute_query(
    "QUERY 5: Tutti i Progetti",
    query5,
    "Lista completa di tutti i progetti con il loro tipo (proprietario/open source)"
)

# ============================================================================
# QUERY 6: Componenti con le Loro Dipendenze
# ============================================================================
query6 = """
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?component ?compName ?dependency ?depName
WHERE {
    ?component rdf:type :SoftwareComponent .
    ?component :hasName ?compName .
    ?component :hasDependency ?dependency .
    ?dependency :hasName ?depName .
}
ORDER BY ?compName
"""

execute_query(
    "QUERY 6: Componenti e Dipendenze",
    query6,
    "Mostra la relazione tra componenti software e le loro dipendenze"
)

# ============================================================================
# QUERY 7: Statistiche Complessità Componenti
# ============================================================================
query7 = """
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?component ?name ?count
WHERE {
    ?component rdf:type :SoftwareComponent .
    ?component :hasName ?name .
    ?component :hasTransitiveDependencyCount ?count .
}
ORDER BY DESC(?count)
"""

execute_query(
    "QUERY 7: Statistiche Complessità",
    query7,
    "Classifica componenti per numero di dipendenze transitive"
)

# ============================================================================
# QUERY 8: Fornitori e Loro Affidabilità
# ============================================================================
query8 = """
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?supplier ?name ?isVerified
WHERE {
    ?supplier rdf:type :Supplier .
    ?supplier :hasName ?name .
    ?supplier :isVerifiedSupplier ?isVerified .
}
ORDER BY DESC(?isVerified) ?name
"""

execute_query(
    "QUERY 8: Fornitori e Affidabilità",
    query8,
    "Lista fornitori ordinati per affidabilità (verificati prima)"
)

# ============================================================================
# QUERY 9: Vulnerabilità nella Supply Chain
# ============================================================================
query9 = """
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?vulnerability ?vulnName ?dependency ?depName
WHERE {
    ?vulnerability rdf:type :SupplyChainVulnerability .
    ?vulnerability :hasName ?vulnName .
    ?dependency :hasVulnerability ?vulnerability .
    ?dependency :hasName ?depName .
}
"""

execute_query(
    "QUERY 9: Vulnerabilità nella Supply Chain",
    query9,
    "Mostra quali dipendenze hanno vulnerabilità note"
)

# ============================================================================
# QUERY 10: Analisi Licenze per Progetto
# ============================================================================
query10 = """
PREFIX : <http://example.org/SoftwareSupplyChainOnto#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?project ?projectName ?license ?licenseName
WHERE {
    ?project rdf:type :Project .
    ?project :hasName ?projectName .
    ?component :partOfProject ?project .
    ?component :usesLicense ?license .
    ?license :hasName ?licenseName .
}
ORDER BY ?projectName ?licenseName
"""

execute_query(
    "QUERY 10: Analisi Licenze per Progetto",
    query10,
    "Mostra quali licenze sono usate in ogni progetto"
)

# ============================================================================
# STATISTICHE FINALI
# ============================================================================
print("=" * 80)
print(" 📊 STATISTICHE ONTOLOGIA")
print("=" * 80)

print(f"\n📦 Classi Principali:")
print(f"  - Progetti:                {len(list(onto.Project.instances()))}")
print(f"  - Componenti Software:     {len(list(onto.SoftwareComponent.instances()))}")
print(f"  - Dipendenze:              {len(list(onto.Dependency.instances()))}")
print(f"  - Fornitori:               {len(list(onto.Supplier.instances()))}")
print(f"  - Vulnerabilità:           {len(list(onto.SupplyChainVulnerability.instances()))}")
print(f"  - Licenze:                 {len(list(onto.License.instances()))}")

print(f"\n🔍 Classi Inferite:")
print(f"  - HighComplexityComponent: {len(list(onto.HighComplexityComponent.instances()))}")
print(f"  - UntrustedDependency:     {len(list(onto.UntrustedDependency.instances()))}")
print(f"  - LicenseConflict:         {len(list(onto.LicenseConflict.instances()))}")
print(f"  - CompromisedSupplyChain:  {len(list(onto.CompromisedSupplyChain.instances()))}")

print("\n" + "=" * 80)
print(" ✅ TEST COMPLETATI")
print("=" * 80)
print("\n💡 Nota: Se le classi inferite mostrano 0 istanze, assicurati di:")
print("  1. Aprire l'ontologia in Protégé")
print("  2. Avviare il reasoner (Reasoner → Start Reasoner)")
print("  3. Sincronizzare (Reasoner → Synchronize Reasoner)")
print("  4. Salvare l'ontologia con le inferenze")
