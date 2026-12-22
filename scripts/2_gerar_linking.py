import pandas as pd
from rdflib import Graph, Namespace, RDF, RDFS, OWL, URIRef
from rdflib.namespace import SKOS

df_map = pd.read_csv("mapping/gb_olia_map.csv")

g = Graph()
GB = Namespace("https://example.org/grambank-olia/")
OLIA = Namespace("http://purl.org/olia/olia.owl#")
g.bind("grambank", GB)
g.bind("olia", OLIA)
g.bind("skos", SKOS)

rel_map = {
    "rdfs:subClassOf": RDFS.subClassOf,
    "skos:relatedMatch": SKOS.relatedMatch,
    "skos:broadMatch": SKOS.broadMatch,
}

for _, row in df_map.iterrows():
    pred = rel_map[row["relation"].strip()]
    olia_val = str(row["olia_class"]).strip()
    
    # Se já for uma URI completa, usa direto; senão, coloca o prefixo OLIA
    if olia_val.startswith("http"):
        target_uri = URIRef(olia_val)
    else:
        target_uri = OLIA[olia_val]
        
    g.add((GB[row["gb_id"].strip()], pred, target_uri))

g.serialize(destination="ontologies/grambank_linking.ttl", format="turtle")
print("Linking Model gerado!")