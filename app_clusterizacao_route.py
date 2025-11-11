# Adicione este código ao seu app.py (após as rotas existentes)

import pandas as pd
import numpy as np

# Carregar os dados de clusterização (após a inicialização da aplicação)
# Certifique-se de que os arquivos CSV estão no diretório raiz do projeto

@app.route('/clusterizacao')
def clusterizacao():
    """
    Página de visualização do Mapa de Proximidade Criminológica
    Exibe os clusters de bairros com padrões de criminalidade semelhantes
    """
    try:
        # Carregar os dados de clusterização
        clusters_df = pd.read_csv('bairro_clusters.csv')
        crime_profile_df = pd.read_csv('cluster_crime_profile.csv', index_col=0)
        
        # Número de clusters
        num_clusters = clusters_df['Cluster'].max() + 1
        
        # Agrupar bairros por cluster
        clusters_data = {}
        cluster_counts = {}
        for cluster_id in range(num_clusters):
            bairros_cluster = clusters_df[clusters_df['Cluster'] == cluster_id]['Bairro'].tolist()
            clusters_data[cluster_id] = sorted(bairros_cluster)
            cluster_counts[cluster_id] = len(bairros_cluster)
        
        # Preparar o perfil de crime para cada cluster
        # O arquivo crime_profile_df tem os clusters como índice e os tipos de crime como colunas
        crime_profiles = {}
        for cluster_id in range(num_clusters):
            if cluster_id in crime_profile_df.index:
                # Converter para dicionário ordenado por valor decrescente
                crime_dict = crime_profile_df.loc[cluster_id].to_dict()
                crime_dict = dict(sorted(crime_dict.items(), key=lambda x: x[1], reverse=True))
                crime_profiles[cluster_id] = crime_dict
            else:
                crime_profiles[cluster_id] = {}
        
        # Exemplos de proximidade criminológica (bairros semelhantes)
        # Para simplificar, vamos usar os bairros mais comuns de cada cluster
        proximity_examples = []
        
        # Função para encontrar bairros similares (mesmo cluster)
        def get_similar_bairros(bairro_name, n=2):
            cluster_id = clusters_df[clusters_df['Bairro'] == bairro_name]['Cluster'].iloc[0]
            similar_bairros = clusters_df[clusters_df['Cluster'] == cluster_id]['Bairro'].tolist()
            similar_bairros.remove(bairro_name)
            return cluster_id, similar_bairros[:n]
        
        # Selecionar alguns bairros para exemplos (os 3 primeiros de cada cluster)
        selected_bairros = set()
        for cluster_id in range(num_clusters):
            for bairro in clusters_data[cluster_id][:1]:  # Apenas o primeiro de cada cluster
                if bairro not in selected_bairros:
                    try:
                        cluster, similares = get_similar_bairros(bairro)
                        proximity_examples.append({
                            'bairro': bairro,
                            'cluster': cluster,
                            'similares': similares
                        })
                        selected_bairros.add(bairro)
                    except:
                        pass
        
        # Estatísticas gerais
        total_registros = len(df_crimes)
        total_bairros = len(clusters_df)
        total_tipos_crime = len(TIPOS_CRIME)
        
        # Renderizar o template com os dados
        return render_template('clusterizacao.html',
                             num_clusters=num_clusters,
                             clusters_data=clusters_data,
                             cluster_counts=cluster_counts,
                             crime_profiles=crime_profiles,
                             proximity_examples=proximity_examples,
                             total_registros=total_registros,
                             total_bairros=total_bairros,
                             total_tipos_crime=total_tipos_crime)
    
    except FileNotFoundError as e:
        return render_template('error.html', 
                             error=f"Arquivo não encontrado: {str(e)}. Certifique-se de que os arquivos de clusterização estão no diretório raiz do projeto."), 404
    except Exception as e:
        return render_template('error.html', 
                             error=f"Erro ao carregar dados de clusterização: {str(e)}"), 500
