import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("matriz_foco_5_linguas.csv")

# Remove colunas de metadados e usa o nome da língua como índice
df_plot = df.set_index("lingua").drop(
    columns=["glottocode", "family_id", "familia"], errors="ignore"
)

# Reordena as linhas: românicas juntas + japonês por último
ordem = [l for l in ["Portuguese", "Italian", "French", "Occitan", "Japanese"] if l in df_plot.index]
df_plot = df_plot.loc[ordem]

# Opcional: remove colunas em que todas as 5 línguas são 1 ou todas são 0
# (deixe comentado se quiser mostrar o panorama completo)
# df_plot = df_plot.loc[:, df_plot.nunique() > 1]

plt.figure(figsize=(14, 4.8))
sns.heatmap(
    df_plot,
    cmap="Blues",
    cbar=False,
    linewidths=0.6,
    linecolor="#E0E0E0",
    xticklabels=True,
    yticklabels=True
)

plt.title("Perfil Tipológico nas Categorias OLiA (Grambank + Glottolog)", fontsize=13, pad=12)
plt.xlabel("Categorias da OLiA", fontsize=11)
plt.ylabel("Línguas em Foco", fontsize=11)
plt.xticks(rotation=45, ha="right")
plt.yticks(rotation=0)
plt.tight_layout()

plt.savefig("heatmap_5_linguas.png", dpi=300)
print("Heatmap salvo em: heatmap_5_linguas.png")