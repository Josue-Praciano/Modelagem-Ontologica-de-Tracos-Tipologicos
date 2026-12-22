import pandas as pd
from rdflib import Graph

# 1. Carrega nomes legíveis do Glottolog (opcional, mas deixa a tabela muito mais clara)
df_glotto = pd.read_csv("data/glottolog/languages.csv")
nomes_glotto = dict(zip(df_glotto["ID"], df_glotto["Name"]))

# 2. Carrega o grafo
g = Graph()
g.parse("ontologies/grambank_linking.ttl", format="turtle")
g.parse("ontologies/data_instances.ttl", format="turtle")

# 3. Consulta SPARQL: todas as combinações Língua x Família x Classe OLiA
query = """
PREFIX grambank: <https://example.org/grambank-olia/>
PREFIX rdfs:     <http://www.w3.org/2000/01/rdf-schema#>
PREFIX skos:     <http://www.w3.org/2004/02/skos/core#>

SELECT DISTINCT ?lingua ?familia ?olia_class
WHERE {
  ?lingua grambank:hasPresentFeature ?param ;
          grambank:inFamily ?familia .
  ?param (rdfs:subClassOf|skos:relatedMatch|skos:broadMatch)+ ?olia_class .
}
"""

linhas = []
for row in g.query(query):
    lang_id = str(row.lingua).split("/")[-1]
    fam_id = str(row.familia).split("/")[-1]
    olia_name = str(row.olia_class).split("#")[-1]
    
    linhas.append({
        "glottocode": lang_id,
        "lingua": nomes_glotto.get(lang_id, lang_id),
        "family_id": fam_id,
        "familia": nomes_glotto.get(fam_id, fam_id),
        "olia_class": olia_name,
        "presente": 1
    })

df_long = pd.DataFrame(linhas)

# 4. Transforma em matriz (Línguas nas linhas, Categorias OLiA nas colunas)
df_matriz = df_long.pivot_table(
    index=["glottocode", "lingua", "family_id", "familia"],
    columns="olia_class",
    values="presente",
    aggfunc="max",
    fill_value=0
).reset_index()

# Salva em CSV (completo) e HTML (amostra para visualização rápida)
df_matriz.to_csv("matriz_lingua_olia.csv", index=False)
df_matriz.head(50).to_html("matriz_lingua_olia.html", index=False)

# Filtrar pelo nome da língua (ou substitua pelos Glottocodes exatos do seu languages.csv)
linguas_foco = ["Occitan", "French", "Italian", "Portuguese", "Japanese"]

# Filtra ignorando maiúsculas/minúsculas e pegando correspondências exatas no Glottolog
df_foco = df_matriz[df_matriz["lingua"].isin(linguas_foco)]

# Se alguma não aparecer com o nome exato (ex: "Standard French" ou "Portuguese"),
# você pode inspecionar quais estão no CSV antes de fechar o filtro:
# print(df_matriz[df_matriz["lingua"].str.contains("Occitan|French|Italian|Portuguese|Japanese", case=False)][["glottocode", "lingua"]])

df_foco.to_csv("matriz_foco_5_linguas.csv", index=False)
df_foco.to_html("matriz_foco_5_linguas.html", index=False)

print(f"Matriz filtrada gerada com {df_foco.shape[0]} línguas!")