#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script per Applicare Regole SWRL Manualmente
Utile per regole che non possono essere espresse in OWL equivalences
"""

import sys
import os

# Fix encoding per Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

from owlready2 import *

# Configurazione
script_dir = os.path.dirname(os.path.abspath(__file__))
onto_file = os.path.join(script_dir, "..", "ontology", "software_supply_chain_populated.owl")
onto_file = os.path.abspath(onto_file)

# Carica ontologia popolata
print(f"Caricamento ontologia da: {onto_file}")
onto = get_ontology(f"file://{onto_file}").load()

print("=" * 80)
print(" 🔧 APPLICAZIONE REGOLE SWRL")
print("=" * 80)

print("\n📊 STATO INIZIALE:")
print("-" * 80)
print(f"  HighComplexityComponent: {len(list(onto.HighComplexityComponent.instances()))}")
print(f"  UntrustedDependency:     {len(list(onto.UntrustedDependency.instances()))}")
print(f"  LicenseConflict:         {len(list(onto.LicenseConflict.instances()))}")
print(f"  CompromisedSupplyChain:  {len(list(onto.CompromisedSupplyChain.instances()))}")

# ============================================================================
# REGOLA 1: HighComplexityComponent
# ============================================================================
print("\n" + "=" * 80)
print(" 📏 REGOLA 1: HighComplexityComponent")
print("=" * 80)
print("SWRL: SoftwareComponent(?c) ∧ hasTransitiveDependencyCount(?c, ?n) ∧ greaterThan(?n, 50)")
print("      → HighComplexityComponent(?c)\n")

high_complexity_count = 0
with onto:
    for component in onto.SoftwareComponent.instances():
        if hasattr(component, 'hasTransitiveDependencyCount') and component.hasTransitiveDependencyCount:
            count = component.hasTransitiveDependencyCount[0]
            if count > 50:
                if onto.HighComplexityComponent not in component.is_a:
                    component.is_a.append(onto.HighComplexityComponent)
                    name = component.hasName[0] if hasattr(component, 'hasName') and component.hasName else component.name
                    print(f"  ✅ {name} ({count} deps) → HighComplexityComponent")
                    high_complexity_count += 1

print(f"\n📊 {high_complexity_count} componenti classificati come HighComplexity")

# ============================================================================
# REGOLA 2: UntrustedDependency
# ============================================================================
print("\n" + "=" * 80)
print(" 🔓 REGOLA 2: UntrustedDependency")
print("=" * 80)
print("SWRL: Dependency(?d) ∧ providedBy(?d, ?s) ∧ Supplier(?s) ∧ isVerifiedSupplier(?s, false)")
print("      → UntrustedDependency(?d)\n")

untrusted_count = 0
with onto:
    for dependency in onto.Dependency.instances():
        if hasattr(dependency, 'providedBy') and dependency.providedBy:
            supplier = dependency.providedBy[0]
            if hasattr(supplier, 'isVerifiedSupplier') and supplier.isVerifiedSupplier:
                if not supplier.isVerifiedSupplier[0]:  # False = non verificato
                    if onto.UntrustedDependency not in dependency.is_a:
                        dependency.is_a.append(onto.UntrustedDependency)
                        dep_name = dependency.hasName[0] if hasattr(dependency, 'hasName') and dependency.hasName else dependency.name
                        sup_name = supplier.hasName[0] if hasattr(supplier, 'hasName') and supplier.hasName else supplier.name
                        print(f"  ⚠️  {dep_name} (da {sup_name}) → UntrustedDependency")
                        untrusted_count += 1

print(f"\n📊 {untrusted_count} dipendenze classificate come Untrusted")

# ============================================================================
# REGOLA 3: LicenseConflict
# ============================================================================
print("\n" + "=" * 80)
print(" ⚖️  REGOLA 3: LicenseConflict")
print("=" * 80)
print("SWRL: Project(?p) ∧ isProprietaryProject(?p, true) ∧ partOfProject(?c, ?p)")
print("      ∧ SoftwareComponent(?c) ∧ usesLicense(?c, ?l) ∧ hasName(?l, 'GPL')")
print("      → LicenseConflict(?p)\n")

license_conflict_count = 0
with onto:
    for project in onto.Project.instances():
        if hasattr(project, 'isProprietaryProject') and project.isProprietaryProject:
            if project.isProprietaryProject[0]:  # True = proprietario
                has_gpl = False
                gpl_components = []
                
                # Trova componenti del progetto
                for component in onto.SoftwareComponent.instances():
                    if hasattr(component, 'partOfProject') and component.partOfProject:
                        if project in component.partOfProject:
                            # Controlla se usa GPL
                            if hasattr(component, 'usesLicense') and component.usesLicense:
                                license = component.usesLicense[0]
                                if hasattr(license, 'hasName') and license.hasName:
                                    if license.hasName[0] == "GPL":
                                        has_gpl = True
                                        gpl_components.append(component)
                
                if has_gpl:
                    if onto.LicenseConflict not in project.is_a:
                        project.is_a.append(onto.LicenseConflict)
                        proj_name = project.hasName[0] if hasattr(project, 'hasName') and project.hasName else project.name
                        print(f"  ⚖️  {proj_name} → LicenseConflict")
                        for comp in gpl_components:
                            comp_name = comp.hasName[0] if hasattr(comp, 'hasName') and comp.hasName else comp.name
                            print(f"      └─ {comp_name} usa GPL")
                        license_conflict_count += 1

print(f"\n📊 {license_conflict_count} progetti con conflitti di licenza")

# ============================================================================
# REGOLA 4: CompromisedSupplyChain
# ============================================================================
print("\n" + "=" * 80)
print(" 🔴 REGOLA 4: CompromisedSupplyChain")
print("=" * 80)
print("SWRL: Project(?p) ∧ partOfProject(?c, ?p) ∧ hasDependency(?c, ?d)")
print("      ∧ Dependency(?d) ∧ hasVulnerability(?d, ?v) ∧ SupplyChainVulnerability(?v)")
print("      → CompromisedSupplyChain(?p)\n")

compromised_count = 0
with onto:
    for project in onto.Project.instances():
        has_vulnerability = False
        vulnerable_info = []
        
        # Trova componenti del progetto
        for component in onto.SoftwareComponent.instances():
            if hasattr(component, 'partOfProject') and component.partOfProject:
                if project in component.partOfProject:
                    # Controlla dipendenze del componente
                    if hasattr(component, 'hasDependency') and component.hasDependency:
                        for dependency in component.hasDependency:
                            # Controlla se la dipendenza ha vulnerabilità
                            if hasattr(dependency, 'hasVulnerability') and dependency.hasVulnerability:
                                has_vulnerability = True
                                dep_name = dependency.hasName[0] if hasattr(dependency, 'hasName') and dependency.hasName else dependency.name
                                vuln_name = dependency.hasVulnerability[0].hasName[0] if hasattr(dependency.hasVulnerability[0], 'hasName') and dependency.hasVulnerability[0].hasName else "Unknown"
                                vulnerable_info.append((dep_name, vuln_name))
        
        if has_vulnerability:
            if onto.CompromisedSupplyChain not in project.is_a:
                project.is_a.append(onto.CompromisedSupplyChain)
                proj_name = project.hasName[0] if hasattr(project, 'hasName') and project.hasName else project.name
                print(f"  🔴 {proj_name} → CompromisedSupplyChain")
                for dep, vuln in vulnerable_info:
                    print(f"      └─ {dep} ha vulnerabilità: {vuln}")
                compromised_count += 1

print(f"\n📊 {compromised_count} progetti con supply chain compromessa")

# ============================================================================
# SALVATAGGIO
# ============================================================================
print("\n" + "=" * 80)
print(" 💾 SALVATAGGIO ONTOLOGIA")
print("=" * 80)

output_file = "../ontology/software_supply_chain_inferred.owl"
onto.save(file=output_file, format="rdfxml")
print(f"✅ Ontologia con inferenze salvata come '{output_file}'")

# ============================================================================
# STATO FINALE
# ============================================================================
print("\n" + "=" * 80)
print(" 📊 STATO FINALE")
print("=" * 80)
print(f"  HighComplexityComponent: {len(list(onto.HighComplexityComponent.instances()))}")
print(f"  UntrustedDependency:     {len(list(onto.UntrustedDependency.instances()))}")
print(f"  LicenseConflict:         {len(list(onto.LicenseConflict.instances()))}")
print(f"  CompromisedSupplyChain:  {len(list(onto.CompromisedSupplyChain.instances()))}")

print("\n" + "=" * 80)
print(" ✅ TUTTE LE REGOLE SWRL APPLICATE CON SUCCESSO!")
print("=" * 80)
print("\n💡 Prossimi passi:")
print("  1. Apri 'software_supply_chain_inferred.owl' in Protégé")
print("  2. Verifica le classificazioni inferite")
print("  3. Esegui 'python test_queries.py' per validare con SPARQL")
