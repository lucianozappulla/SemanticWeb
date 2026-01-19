from rdflib import Graph, Namespace
import owlrl

def main():
    # 1. Load the ontology
    g = Graph()
    ontology_file = "ontology/software_supply_chain_onto.ttl"
    try:
        g.parse(ontology_file, format="turtle")
        print(f"Successfully loaded ontology from {ontology_file}. Triples: {len(g)}")
    except Exception as e:
        print(f"Error loading ontology: {e}")
        return

    # 2. Bind Namespace
    SSCO = Namespace("http://example.org/SoftwareSupplyChainOnto#")
    g.bind("ssco", SSCO)

    # --- DEMO: Dynamic Population via Python ---
    # Example: Adding a new Project and Component programmatically
    from rdflib import URIRef, Literal, RDF
    
    print("\n[INFO] Populating dynamic data...")
    project_z = SSCO["ProjectZ"]
    component_z = SSCO["ComponentZ"]
    
    # Add triples: ProjectZ is a Project, hasName "Project Z Dynamic"
    g.add((project_z, RDF.type, SSCO.Project))
    g.add((project_z, SSCO.hasName, Literal("Project Z Dynamic")))
    g.add((project_z, SSCO.isProprietaryProject, Literal(True))) # Triggers LicenseConflict if it uses GPL (defined below)

    # ComponentZ is part of ProjectZ, uses GPL license
    g.add((component_z, RDF.type, SSCO.SoftwareComponent))
    g.add((component_z, SSCO.partOfProject, project_z))
    g.add((component_z, SSCO.usesLicense, SSCO.GPL)) 
    
    print(f"Added {project_z} and {component_z} to the graph.")
    # -------------------------------------------

    # Note: The TTL file already has materialized inferences included for the ABox.
    # However, to be thorough and as requested, we can run OWL RL inference.
    # This expands the graph based on OWL 2 RL semantics.
    print("Running OWL RL Reasoner...")
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
    print(f"Reasoning complete. Triples after inference: {len(g)}")

    # 3. SPARQL Queries

    print("\n--- a) Progetti con supply chain compromessa ---")
    query_a = """
    SELECT ?p WHERE {
        ?p a ssco:CompromisedSupplyChain .
    }
    """
    results_a = g.query(query_a)
    for row in results_a:
        print(f"Project URI: {row.p}")

    print("\n--- b) Dipendenze non fidate ---")
    query_b = """
    SELECT ?d WHERE {
        ?d a ssco:UntrustedDependency .
    }
    """
    results_b = g.query(query_b)
    for row in results_b:
        print(f"Dependency URI: {row.d}")

    print("\n--- c) Progetti con conflitto di licenza ---")
    query_c = """
    SELECT ?p WHERE {
        ?p a ssco:LicenseConflict .
    }
    """
    results_c = g.query(query_c)
    for row in results_c:
        print(f"Project URI: {row.p}")

    print("\n--- d) Componenti ad alta complessità ---")
    query_d = """
    SELECT ?c ?n WHERE {
        ?c a ssco:HighComplexityComponent ;
           ssco:hasTransitiveDependencyCount ?n .
    }
    """
    results_d = g.query(query_d)
    for row in results_d:
        print(f"Component: {row.c}, Count: {row.n}")

if __name__ == "__main__":
    main()
