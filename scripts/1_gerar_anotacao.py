import pandas as pd
from rdflib import Graph, Namespace, Literal, RDF, RDFS, OWL

df_params = pd.read_csv("data/grambank/parameters.csv")

g = Graph()
GB = Namespace("https://example.org/grambank-olia/")
g.bind("grambank", GB)
g.bind("owl", OWL)
g.bind("rdfs", RDFS)

for _, row in df_params.iterrows():
    param_uri = GB[row["ID"]]
    g.add((param_uri, RDF.type, OWL.Class))
    g.add((param_uri, RDFS.label, Literal(row["Name"], lang="en")))
    
    # Se quiser preservar o domínio (ex: Nominal, Verbal, etc.) se existir na tabela
    if pd.notna(row.get("Description")):
        g.add((param_uri, RDFS.comment, Literal(row["Description"], lang="en")))

g.serialize(destination="ontologies/grambank_annotation.ttl", format="turtle")
print("Annotation Model gerado!")