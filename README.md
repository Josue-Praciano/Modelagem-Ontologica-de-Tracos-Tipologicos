![imagens](https://github.com/Josue-Praciano/Modelagem-Ontologica-de-Tracos-Tipologicos/imagens/PPGI-ufrj-logo.png)

# Pesquisa em Linguística Computacional e Ontologias — PPGI/UFRJ

# Integração de Glottolog, Grambank e OLiA na Estruturação de Línguas para LLMs e MNMT

Resumo: Este repositório contém o pipeline completo desenvolvido para integrar dados genealógicos (**Glottolog**), traços tipológicos empíricos (**Grambank** no padrão CLDF) e ontologias formais modulares (**OLiA** — *Ontologies of Linguistic Annotation*), visando estruturar, comparar e visualizar o perfil gramatical de línguas em cenários de Tradução Automática Neural Multilíngue (MNMT) e Modelos de Linguagem (LLMs/SLMs).

O objetivo do projeto é substituir a visão atomística de línguas como identificadores isolados por uma infraestrutura semântica auditável e reprodutível, avaliando as convergências e divergências entre **português, italiano, francês, occitano e japonês** e investigando como a ancoragem tipológica favorece a transferência positiva (como a formação de subespaços de alto recurso para o occitano).

Autor: Josué David Praciano [Programa de Pós-Graduação em Informática/UFRJ]

---

## Metodologia do Projeto

A arquitetura semântica foi estruturada em três camadas modulares — genealogia (Glottolog), traços empíricos (Grambank) e formalização ontológica (OLiA) —, substituindo o GOLD (*General Ontology for Linguistic Description*) pela OLiA devido à sua manutenção ativa no ecossistema LLOD (*Linguistic Linked Open Data*) e à separação entre Modelos de Anotação e Modelo de Referência via *Linking Models*.

O pipeline foi dividido em quatro etapas principais: geração do modelo de anotação, criação do modelo de ligação, geração de instâncias/validação via SPARQL e extração matricial/análise visual.

### 1. Geração do Modelo de Anotação (*Annotation Model*)
Para preservar integralmente as definições operacionais originais do Grambank sem distorções teóricas, os parâmetros foram convertidos automaticamente para classes OWL.
- **Estratégia:** Leitura do arquivo `parameters.csv` (padrão CLDF) do Grambank e serialização em formato Turtle (`.ttl`), preservando rótulos e descrições originais em inglês.
- script disponível em [1_gerar_anotacao.py](scripts/1_gerar_anotacao.py)

### 2. Modelo de Ligação (*Linking Model*) — Grambank $\rightarrow$ OLiA
Com base na inspeção prévia da hierarquia de `olia.owl` no **Protégé Desktop**, foi elaborada uma planilha auditável (`mappings/gb_olia_map.csv`) conectando 12 grupos de parâmetros do Grambank às classes da OLiA (`Adposition`, `Adjective`, `Affix`, `AspectFeature`, `DefiniteArticle`, `GenderFeature`, `IndefiniteArticle`, `Negation`, `NegativeParticle`, `NumberFeature`, `PersonFeature` e `WordOrderInverse`).
- **Estratégia:** Sob a *Open World Assumption*, evitaram-se equivalências estritas (`owl:equivalentClass`), priorizando `rdfs:subClassOf` para correspondências diretas e propriedades SKOS (`skos:relatedMatch` e `skos:broadMatch`) para conceitos comparativos de escopo mais amplo.
- script disponível em [2_gerar_linking.py](scripts/2_gerar_linking.py)

### 3. Instâncias Empíricas e Validação via SPARQL
Cruzamento entre os identificadores persistentes do Glottolog (`Glottocodes` e `Family_ID`) e os valores binários registrados no Grambank (`values.csv`).
- **Validação:** O grafo unificado (`olia.owl`, `grambank_annotation.ttl`, `grambank_linking.ttl` e `data_instances.ttl`) totalizou **75.542 triplas** e **2.461 línguas** conectadas, validadas via consultas SPARQL quanto à integridade das URIs, ausência de prefixos duplicados e coerência tipológica por família linguística.
- scripts disponíveis em [3_gerar_instancias.py](scripts/3_gerar_instancias.py) e [4_validar_grafo.py](scripts/4_validar_grafo.py)

### 4. Extração da Matriz e Análise Visual
Para inspecionar o recorte de pesquisa (**português, italiano, francês, occitano e japonês**), o grafo validado foi consultado via SPARQL e pivotado em uma matriz binária **Língua × Categoria OLiA**.
- **Visualização de Dados:** Geração de um mapa de calor (*heatmap*) destacando o núcleo comum, a fronteira românico-japonesa e as divergências internas (`Negation` e `NumberFeature`).
- **Visualização Ontológica:** Adoção de diagrama declarativo em **Mermaid** (em substituição a simulações físicas via `pyvis` e à reestruturação completa em UFO/OntoUML), permitindo versionamento em texto puro junto aos scripts e exportação vetorial em SVG.
- scripts disponíveis em [5_extrair_matriz.py](scripts/5_extrair_matriz.py) e [6_gerar_heatmap.py](scripts/6_gerar_heatmap.py)

---

## Arquivos disponibilizados
- Dados brutos imutáveis em formato CLDF (`data/glottolog/` e `data/grambank/`)
- Planilha auditável de mapeamento tipológico-ontológico (`mappings/gb_olia_map.csv`)
- Ontologias geradas em formato Turtle (`ontologies/grambank_annotation.ttl`, `ontologies/grambank_linking.ttl` e `ontologies/data_instances.ttl`) e modelo de referência `olia.owl`
- Matriz completa (`matriz_lingua_olia.csv` e `.html`) e matriz filtrada do recorte de pesquisa (`matriz_foco_5_linguas.csv` e `.html`)
- Scripts Python de construção, validação, extração e visualização (`scripts/`)

---

## Imagens disponibilizadas
- Mapa de calor (*heatmap*) das 12 categorias OLiA para as 5 línguas em foco:
![imagens](https://github.com/Josue-Praciano/Modelagem-Ontologica-de-Tracos-Tipologicos/outputs/heatmap_5_linguas.png)
- Diagrama estrutural da ontologia em 3 camadas (Glottolog $\rightarrow$ Grambank $\rightarrow$ OLiA) em Mermaid:
![iamgens](https://github.com/Josue-Praciano/Modelagem-Ontologica-de-Tracos-Tipologicos/imagens/diagrama_ontologia_mermaid.png)

---

## Como reproduzir
Execute os scripts **a partir da pasta raiz do projeto** na seguinte ordem:

```bash
pip install pandas rdflib matplotlib seaborn
python scripts/1_gerar_anotacao.py
python scripts/2_gerar_linking.py
python scripts/3_gerar_instancias.py
python scripts/4_validar_grafo.py
python scripts/5_extrair_matriz.py
python scripts/6_gerar_heatmap.py
```

---

## Como citar:
PRACIANO, J. D. Modelagem Ontológica de Traços Tipológicos para Categorização em MNMT. GitHub, 2026. Disponível em: https://github.com/Josue-Praciano/Modelagem-Ontologica-de-Tracos-Tipologicos.

---

## Uso de IA Generativa
Este projeto utilizou o modelo Gemini (Google) de forma complementar para suporte técnico e desenvolvimento, aplicado nas seguintes tarefas:
Estruturação do Pipeline e Depuração: Auxílio na escrita dos scripts em Python (rdflib, pandas, matplotlib/seaborn) e diagnóstico de inconsistências de URIs nas consultas SPARQL.
Documentação e Visualização: Apoio na geração do diagrama declarativo em Mermaid e na revisão da documentação técnica.

Nota: Toda a concepção conceitual da pesquisa, a fundamentação teórica de linguística computacional, as decisões de mapeamento ontológico e a análise crítica dos resultados foram de autoria inteiramente humana.

