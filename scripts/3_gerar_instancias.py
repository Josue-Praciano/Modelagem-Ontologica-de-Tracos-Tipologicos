import pandas as pd
from rdflib import Graph, Namespace, Literal, RDF

df_lang = pd.read_csv("data/glottolog/languages.csv")
df_vals = pd.read_csv("data/grambank/values.csv")

# Filtra apenas os parâmetros que você já mapeou para não gerar um grafo gigante no início
df_map = pd.read_csv("mapping/gb_olia_map.csv")
mapped_ids = set(df_map["gb_id"].str.strip())
df_vals = df_vals[df_vals["Parameter_ID"].isin(mapped_ids)]

g = Graph()
GLOTTO = Namespace("https://glottolog.org/resource/languoid/id/")
GB = Namespace("https://example.org/grambank-olia/")
g.bind("glotto", GLOTTO)
g.bind("grambank", GB)

# 1. Adiciona relação Língua -> Família (Glottolog)
for _, row in df_lang.iterrows():
    lang_uri = GLOTTO[row["ID"]]
    if pd.notna(row.get("Family_ID")):
        g.add((lang_uri, GB.inFamily, GLOTTO[row["Family_ID"]]))

# 2. Adiciona Língua -> Valor (Grambank)
# Aqui registramos quando o traço está presente ("1") ou ausente ("0")
for _, row in df_vals.iterrows():
    val = str(row["Value"]).strip()
    if val in ("0", "1"):
        lang_uri = GLOTTO[row["Language_ID"]]
        param_uri = GB[row["Parameter_ID"]]
        if val == "1":
            g.add((lang_uri, GB.hasPresentFeature, param_uri))
        else:
            g.add((lang_uri, GB.hasAbsentFeature, param_uri))

g.serialize(destination="ontologies/data_instances.ttl", format="turtle")
print("Instâncias geradas!")