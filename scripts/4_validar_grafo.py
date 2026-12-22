from rdflib import Graph

g = Graph()
g.parse("ontologies/olia.owl", format="xml")
g.parse("ontologies/grambank_annotation.ttl", format="turtle")
g.parse("ontologies/grambank_linking.ttl", format="turtle")
g.parse("ontologies/data_instances.ttl", format="turtle")

query = """
PREFIX glotto:   <https://glottolog.org/resource/languoid/id/>
PREFIX grambank: <https://example.org/grambank-olia/>
PREFIX olia:     <http://purl.org/olia/olia.owl#>
PREFIX rdfs:     <http://www.w3.org/2000/01/rdf-schema#>
PREFIX skos:     <http://www.w3.org/2004/02/skos/core#>

SELECT ?familia (COUNT(DISTINCT ?lingua) AS ?qtd)
WHERE {
  ?lingua grambank:inFamily ?familia ;
          grambank:hasPresentFeature ?param .
  ?param (rdfs:subClassOf|skos:relatedMatch|skos:broadMatch)+ olia:DefiniteArticle .
}
GROUP BY ?familia
ORDER BY DESC(?qtd)
LIMIT 10
"""

for row in g.query(query):
    print(f"Família: {row.familia} | Línguas com traço: {row.qtd}")
    
print(f"Total de triplas carregadas: {len(g)}")

# 1. Verifica quais ligações Grambank -> OLiA existem de fato
print("\n--- Ligações encontradas ---")
for row in g.query("""
  PREFIX grambank: <https://example.org/grambank-olia/>
  SELECT ?p ?rel ?o WHERE {
    ?p ?rel ?o .
    FILTER(STRSTARTS(STR(?p), "https://example.org/grambank-olia/"))
    FILTER(STRSTARTS(STR(?o), "http://purl.org/olia/olia.owl#"))
  } LIMIT 10
"""):
    print(row.p, "|", row.rel, "|", row.o)

# 2. Conta quantas línguas têm traços presentes
for row in g.query("""
  PREFIX grambank: <https://example.org/grambank-olia/>
  SELECT (COUNT(DISTINCT ?lingua) AS ?total) WHERE {
    ?lingua grambank:hasPresentFeature ?param .
  }
"""):
    print(f"\nLínguas com algum traço presente: {row.total}")