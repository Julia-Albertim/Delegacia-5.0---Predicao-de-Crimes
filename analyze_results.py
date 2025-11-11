import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Carregar os dados
embeddings_df = pd.read_csv('bairro_embeddings.csv', header=None, index_col=0)
embeddings = embeddings_df.values
bairros = embeddings_df.index.values

clusters_df = pd.read_csv('bairro_clusters.csv')
clusters = clusters_df['Cluster'].values

# 2. Redução de Dimensionalidade para Visualização (PCA)
# PCA é mais rápido e bom para uma primeira visualização
pca = PCA(n_components=2)
embeddings_pca = pca.fit_transform(embeddings)

# 3. Visualização dos Clusters (PCA)
plt.figure(figsize=(10, 8))
sns.scatterplot(x=embeddings_pca[:, 0], y=embeddings_pca[:, 1], hue=clusters, palette='viridis', legend='full')

# Adicionar rótulos dos bairros (apenas para os primeiros 10 para não poluir)
for i in range(len(bairros)):
    if i < 10: # Limitar o número de rótulos para melhor visualização
        plt.text(embeddings_pca[i, 0] + 0.01, embeddings_pca[i, 1], bairros[i], fontsize=9)

plt.title('Mapa de Proximidade Criminológica (PCA)')
plt.xlabel('Componente Principal 1')
plt.ylabel('Componente Principal 2')
plt.savefig('cluster_map_pca.png')
print("Mapa de Proximidade Criminológica (PCA) salvo em 'cluster_map_pca.png'.")

# 4. Análise da Composição dos Clusters
# Carregar os dados originais para entender o perfil de crime de cada cluster
df_original = pd.read_csv('Delegacia-5.0---Predicao-de-Crimes/data/crimes_pe.csv')
df_original['bairro'] = df_original['bairro'].str.strip().str.lower()

# Juntar os clusters com os dados originais
df_analysis = pd.merge(df_original, clusters_df, left_on='bairro', right_on='Bairro', how='left')

# Calcular a frequência de crimes por cluster
crime_profile = df_analysis.groupby(['Cluster', 'tipo_crime']).size().unstack(fill_value=0)
crime_profile_norm = crime_profile.div(crime_profile.sum(axis=1), axis=0)

# Salvar o perfil de crime para análise no relatório
crime_profile_norm.to_csv('cluster_crime_profile.csv')
print("Perfil de crime dos clusters salvo em 'cluster_crime_profile.csv'.")

# 5. Geração de Insights (Exemplo de bairros semelhantes)
# Encontrar bairros próximos no espaço de embedding (mesmo cluster)
def get_similar_bairros(bairro_name, results_df, n=3):
    cluster_id = results_df[results_df['Bairro'] == bairro_name]['Cluster'].iloc[0]
    similar_bairros = results_df[results_df['Cluster'] == cluster_id]['Bairro'].tolist()
    similar_bairros.remove(bairro_name)
    
    # Para ser mais preciso, vamos calcular a distância euclidiana dentro do cluster
    bairro_index = np.where(bairros == bairro_name)[0][0]
    bairro_vec = embeddings[bairro_index]
    
    similar_indices = [np.where(bairros == b)[0][0] for b in similar_bairros]
    similar_vectors = embeddings[similar_indices]
    
    distances = np.linalg.norm(similar_vectors - bairro_vec, axis=1)
    
    sorted_indices = np.argsort(distances)
    closest_bairros = [similar_bairros[i] for i in sorted_indices[:n]]
    
    return closest_bairros, cluster_id

# Exemplos de proximidade para o relatório
print("\nExemplos de Proximidade Criminológica:")
bairro_exemplo_1 = 'boa viagem'
similares_1, cluster_1 = get_similar_bairros(bairro_exemplo_1, clusters_df, n=2)
print(f"O bairro '{bairro_exemplo_1}' (Cluster {cluster_1}) é mais similar a: {', '.join(similares_1)}")

bairro_exemplo_2 = 'ibura'
similares_2, cluster_2 = get_similar_bairros(bairro_exemplo_2, clusters_df, n=2)
print(f"O bairro '{bairro_exemplo_2}' (Cluster {cluster_2}) é mais similar a: {', '.join(similares_2)}")

bairro_exemplo_3 = 'centro'
similares_3, cluster_3 = get_similar_bairros(bairro_exemplo_3, clusters_df, n=2)
print(f"O bairro '{bairro_exemplo_3}' (Cluster {cluster_3}) é mais similar a: {', '.join(similares_3)}")
