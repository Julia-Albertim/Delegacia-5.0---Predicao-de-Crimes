import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

# Carregar os dados
file_path = r'C:\Users\julia\Downloads\delegacia_5_0\data\crimes_pe.csv'
df = pd.read_csv(file_path)

# 1. Pré-processamento: Focar nas colunas essenciais
# Usaremos 'bairro' como a entidade a ser codificada e 'tipo_crime' como a "característica"
df_proc = df[['bairro', 'tipo_crime']].copy()

# Limpeza básica: remover nulos e garantir que os nomes dos bairros e crimes estejam em caixa baixa
df_proc.dropna(inplace=True)
df_proc['bairro'] = df_proc['bairro'].str.strip().str.lower()
df_proc['tipo_crime'] = df_proc['tipo_crime'].str.strip().str.lower()

# 2. Codificação das entidades
# Codificar 'tipo_crime' para que possamos usá-lo como entrada para o modelo de embeddings
crime_encoder = LabelEncoder()
df_proc['crime_id'] = crime_encoder.fit_transform(df_proc['tipo_crime'])

# 3. Criar o conjunto de dados para o modelo de embeddings
# O modelo de embeddings será treinado para aprender uma representação vetorial para cada 'crime_id'.
# O objetivo final é ter um vetor para cada BAIRRO.

# Para o modelo de embeddings, precisamos de pares (bairro, crime_id)
# O modelo de Deep Learning será uma rede que recebe um crime_id e tenta prever o bairro (ou vice-versa),
# mas o que nos interessa é a camada de embedding do crime_id.

# Abordagem 1: Frequência de crimes por bairro (Feature Vector)
# Esta é a abordagem mais simples e direta para o K-Means, mas não usa Deep Learning para gerar o embedding do bairro.
# Para usar Deep Learning, precisamos de uma abordagem que gere um embedding para o BAIRRO.

# Abordagem 2: Deep Learning para gerar o embedding do BAIRRO
# Vamos criar um modelo que recebe o ID do BAIRRO e tenta prever o TIPO DE CRIME mais frequente,
# ou que recebe o TIPO DE CRIME e tenta prever o BAIRRO.
# A camada de Embedding do BAIRRO será o nosso "Deep Embedding".

# Vamos usar a abordagem de "Skip-gram" simplificada: dado um crime, prever o bairro onde ele ocorreu.

# Codificar 'bairro'
bairro_encoder = LabelEncoder()
df_proc['bairro_id'] = bairro_encoder.fit_transform(df_proc['bairro'])

# Salvar os mapeamentos para uso posterior
bairro_mapping = dict(zip(bairro_encoder.classes_, bairro_encoder.transform(bairro_encoder.classes_)))
crime_mapping = dict(zip(crime_encoder.classes_, crime_encoder.transform(crime_encoder.classes_)))

# Preparar os dados de entrada (X) e saída (Y) para o modelo de Deep Learning
# X: crime_id (input)
# Y: bairro_id (output)
X = df_proc['bairro_id'].values
Y = df_proc['crime_id'].values

# Salvar os dados processados e os mapeamentos
np.save('X_bairros.npy', X)
np.save('Y_crimes.npy', Y)
np.save('bairro_classes.npy', bairro_encoder.classes_)
np.save('crime_classes.npy', crime_encoder.classes_)

print(f"Dados processados e salvos. Total de {len(df_proc)} ocorrências.")
print(f"Total de {len(bairro_encoder.classes_)} bairros únicos.")
print(f"Total de {len(crime_encoder.classes_)} tipos de crime únicos.")
print("Classes de Bairros (amostra):", bairro_encoder.classes_[:5])
print("Classes de Crimes (amostra):", crime_encoder.classes_[:5])
