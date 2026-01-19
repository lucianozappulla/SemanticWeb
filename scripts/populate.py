#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script di Popolamento per Software Supply Chain Ontology
Genera automaticamente dati di test per progetti, componenti, dipendenze e vulnerabilità
"""

import sys
import os

# Fix encoding per Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

from owlready2 import *
import random

# Configurazione
script_dir = os.path.dirname(os.path.abspath(__file__))
onto_file = os.path.join(script_dir, "..", "ontology", "software_supply_chain_onto.ttl")
onto_file = os.path.abspath(onto_file)

print(f"Caricamento ontologia da: {onto_file}")
onto = get_ontology(f"file://{onto_file}").load()

print("=" * 80)
print(" 📦 POPOLAMENTO SOFTWARE SUPPLY CHAIN ONTOLOGY")
print("=" * 80)

# Lista di nomi realistici per progetti
project_names = [
    "E-Commerce Platform", "Mobile Banking App", "Healthcare Portal",
    "IoT Dashboard", "Cloud Storage Service", "Analytics Engine",
    "Payment Gateway", "Social Media App", "Video Streaming Service",
    "Enterprise CRM", "Supply Chain Manager", "AI Model Trainer"
]

# Lista di nomi per componenti
component_prefixes = ["Auth", "API", "Database", "Cache", "Queue", "Logger", 
                      "Parser", "Validator", "Encoder", "Renderer"]

# Lista di nomi per dipendenze
dependency_names = [
    "express", "react", "lodash", "axios", "moment", "webpack",
    "babel", "eslint", "jest", "typescript", "vue", "angular",
    "spring-boot", "hibernate", "jackson", "log4j", "junit", "mockito"
]

# Lista di vulnerabilità comuni
vulnerability_names = [
    "SQL Injection", "XSS Attack", "CSRF Vulnerability", "Buffer Overflow",
    "Remote Code Execution", "Path Traversal", "XML External Entity",
    "Insecure Deserialization", "Security Misconfiguration", "Broken Authentication"
]

# Lista di fornitori
supplier_names = [
    "Apache Foundation", "NPM Registry", "Maven Central", "PyPI",
    "Unknown Source", "Deprecated Maintainer", "Community Project",
    "Enterprise Vendor", "Open Source Collective", "Individual Developer"
]

print("\n🏗️  FASE 1: Creazione Fornitori")
print("-" * 80)

suppliers = []
with onto:
    for i, name in enumerate(supplier_names):
        supplier = onto.Supplier(f"Supplier_{i+1}")
        supplier.hasName = [name]
        # 70% verificati, 30% non verificati
        supplier.isVerifiedSupplier = [random.random() > 0.3]
        suppliers.append(supplier)
        status = "✓ Verified" if supplier.isVerifiedSupplier[0] else "✗ Unverified"
        print(f"  {status} {name}")

print(f"\n✅ {len(suppliers)} fornitori creati")

print("\n🔒 FASE 2: Creazione Vulnerabilità")
print("-" * 80)

vulnerabilities = []
with onto:
    for i, name in enumerate(vulnerability_names):
        vuln = onto.SupplyChainVulnerability(f"Vuln_{i+1}")
        vuln.hasName = [name]
        vulnerabilities.append(vuln)
        print(f"  🔴 {name}")

print(f"\n✅ {len(vulnerabilities)} vulnerabilità create")

print("\n📜 FASE 3: Creazione Licenze")
print("-" * 80)

licenses = []
license_names = ["MIT", "GPL", "Apache-2.0", "BSD-3-Clause", "Proprietary", "LGPL", "MPL-2.0"]
with onto:
    for name in license_names:
        lic = onto.License(f"License_{name.replace('-', '_').replace('.', '_')}")
        lic.hasName = [name]
        licenses.append(lic)
        print(f"  📄 {name}")

print(f"\n✅ {len(licenses)} licenze create")

print("\n📦 FASE 4: Creazione Dipendenze")
print("-" * 80)

dependencies = []
with onto:
    for i, name in enumerate(dependency_names):
        dep = onto.Dependency(f"Dep_{i+1}")
        dep.hasName = [name]
        dep.providedBy = [random.choice(suppliers)]
        
        # 20% hanno vulnerabilità
        if random.random() < 0.2:
            dep.hasVulnerability = [random.choice(vulnerabilities)]
            print(f"  ⚠️  {name} (da {dep.providedBy[0].hasName[0]}) - VULNERABILE")
        else:
            print(f"  ✓ {name} (da {dep.providedBy[0].hasName[0]})")
        
        dependencies.append(dep)

print(f"\n✅ {len(dependencies)} dipendenze create")

print("\n🧩 FASE 5: Creazione Progetti e Componenti")
print("-" * 80)

projects = []
components = []

with onto:
    for i, proj_name in enumerate(project_names):
        # Crea progetto
        project = onto.Project(f"AutoProject_{i+1}")
        project.hasName = [proj_name]
        # 40% proprietari, 60% open source
        is_proprietary = random.random() < 0.4
        project.isProprietaryProject = [is_proprietary]
        projects.append(project)
        
        proj_type = "🔒 Proprietary" if is_proprietary else "🌐 Open Source"
        print(f"\n  {proj_type}: {proj_name}")
        
        # Crea 2-4 componenti per progetto
        num_components = random.randint(2, 4)
        for j in range(num_components):
            comp_name = f"{random.choice(component_prefixes)}Component_{i+1}_{j+1}"
            component = onto.SoftwareComponent(f"AutoComp_{i+1}_{j+1}")
            component.hasName = [comp_name]
            component.partOfProject = [project]
            
            # Assegna licenza
            if is_proprietary:
                # Progetti proprietari usano licenze proprietarie o permissive
                component.usesLicense = [random.choice([l for l in licenses if "Proprietary" in l.hasName[0] or "MIT" in l.hasName[0] or "Apache" in l.hasName[0]])]
            else:
                # Progetti open source possono usare qualsiasi licenza
                component.usesLicense = [random.choice(licenses)]
            
            # Assegna 1-5 dipendenze
            num_deps = random.randint(1, 5)
            component.hasDependency = random.sample(dependencies, min(num_deps, len(dependencies)))
            
            # Conta dipendenze transitive (simulato)
            component.hasTransitiveDependencyCount = [random.randint(5, 150)]
            
            components.append(component)
            
            dep_count = component.hasTransitiveDependencyCount[0]
            complexity = "🔴 HIGH" if dep_count > 50 else "🟡 MEDIUM" if dep_count > 20 else "🟢 LOW"
            print(f"    └─ {comp_name}")
            print(f"       ├─ License: {component.usesLicense[0].hasName[0]}")
            print(f"       ├─ Dependencies: {len(component.hasDependency)}")
            print(f"       └─ Complexity: {complexity} ({dep_count} transitive deps)")

print(f"\n✅ {len(projects)} progetti e {len(components)} componenti creati")

# Salvataggio
print("\n" + "=" * 80)
print(" 💾 SALVATAGGIO ONTOLOGIA")
print("=" * 80)

output_file = "../ontology/software_supply_chain_populated.owl"
onto.save(file=output_file, format="rdfxml")
print(f"✅ Ontologia popolata salvata come '{output_file}'")

# Statistiche finali
print("\n" + "=" * 80)
print(" 📊 STATISTICHE FINALI")
print("=" * 80)
print(f"  Fornitori:      {len(suppliers)}")
print(f"  Vulnerabilità:  {len(vulnerabilities)}")
print(f"  Licenze:        {len(licenses)}")
print(f"  Dipendenze:     {len(dependencies)}")
print(f"  Progetti:       {len(projects)}")
print(f"  Componenti:     {len(components)}")
print(f"\n  Progetti Proprietari: {sum(1 for p in projects if p.isProprietaryProject[0])}")
print(f"  Progetti Open Source: {sum(1 for p in projects if not p.isProprietaryProject[0])}")
print(f"\n  Fornitori Verificati:   {sum(1 for s in suppliers if s.isVerifiedSupplier[0])}")
print(f"  Fornitori Non Verificati: {sum(1 for s in suppliers if not s.isVerifiedSupplier[0])}")
print(f"\n  Dipendenze Vulnerabili: {sum(1 for d in dependencies if hasattr(d, 'hasVulnerability') and d.hasVulnerability)}")
print(f"  Dipendenze Sicure:      {sum(1 for d in dependencies if not hasattr(d, 'hasVulnerability') or not d.hasVulnerability)}")

print("\n" + "=" * 80)
print(" ✅ POPOLAMENTO COMPLETATO CON SUCCESSO!")
print("=" * 80)
print("\n💡 Prossimi passi:")
print("  1. Apri l'ontologia in Protégé")
print("  2. Avvia il reasoner (HermiT o Pellet)")
print("  3. Esegui 'python test_queries.py' per validare le inferenze")
