import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# 1. Carregar os embeddings
embeddings_df = pd.read_csv('bairro_embeddings.csv', header=None, index_col=0)
bairros = embeddings_df.index.values
embeddings = embeddings_df.values

# 2. Padronizar os dados (opcional, mas boa prática para K-Means)
scaler = StandardScaler()
embeddings_scaled = scaler.fit_transform(embeddings)

# 3. Determinar o número ideal de clusters (K) usando o Método do Cotovelo (Elbow Method)
# Vamos testar de 1 a 10 clusters
max_k = min(10, len(bairros) - 1) # Não mais que 10 clusters ou o número de bairros - 1
inertia = []
for k in range(1, max_k + 1):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(embeddings_scaled)
    inertia.append(kmeans.inertia_)

# Plotar o Método do Cotovelo
plt.figure(figsize=(8, 5))
plt.plot(range(1, max_k + 1), inertia, marker='o')
plt.title('Método do Cotovelo para K-Means')
plt.xlabel('Número de Clusters (K)')
plt.ylabel('Inércia')
plt.grid(True)
plt.savefig('elbow_method.png')
print("Gráfico do Método do Cotovelo salvo em 'elbow_method.png'.")

# 4. Escolher um K (vamos escolher K=4 como um valor inicial razoável para fins de demonstração)
# Em um projeto real, o usuário analisaria o gráfico.
# Para este projeto, vamos escolher K=4, pois é um número pequeno e permite uma boa visualização.
K_FINAL = 4

# 5. Aplicar o K-Means com o K escolhido
kmeans_final = KMeans(n_clusters=K_FINAL, random_state=42, n_init=10)
clusters = kmeans_final.fit_predict(embeddings_scaled)

# 6. Salvar os resultados
results_df = pd.DataFrame({'Bairro': bairros, 'Cluster': clusters})
results_df.to_csv('bairro_clusters.csv', index=False)

print(f"\nClusterização K-Means concluída com K={K_FINAL}.")
print("Resultados salvos em 'bairro_clusters.csv'.")

# 7. Exibir a distribuição dos clusters (para fins de relatório)
print("\nDistribuição dos Bairros por Cluster:")
print(results_df['Cluster'].value_counts().sort_index())

# 8. Exibir uma amostra dos bairros em cada cluster
print("\nAmostra de Bairros por Cluster:")
for i in range(K_FINAL):
    cluster_bairros = results_df[results_df['Cluster'] == i]['Bairro'].tolist()
    print(f"Cluster {i} ({len(cluster_bairros)} bairros): {cluster_bairros[:3]}...")
