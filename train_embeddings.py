import numpy as np
import pandas as pd
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Embedding, Flatten, Dense, Input
from tensorflow.keras.optimizers import Adam
from sklearn.model_selection import train_test_split

# 1. Carregar os dados processados
X_bairros = np.load('X_bairros.npy')
Y_crimes = np.load('Y_crimes.npy')
bairro_classes = np.load('bairro_classes.npy', allow_pickle=True)
crime_classes = np.load('crime_classes.npy', allow_pickle=True)

num_bairros = len(bairro_classes)
num_crimes = len(crime_classes)
embedding_dim = 10 # Dimensão do embedding, um valor razoável para o número de bairros (52)

# 2. Preparar os dados para o treinamento
# Usaremos os IDs dos bairros como entrada (X) e os IDs dos crimes como saída (Y)
# O modelo será treinado para prever o tipo de crime dado o bairro.
# A saída (Y) precisa ser codificada em one-hot, pois é um problema de classificação multi-classe.
from tensorflow.keras.utils import to_categorical
Y_crimes_one_hot = to_categorical(Y_crimes, num_classes=num_crimes)

# Dividir os dados em treino e teste
X_train, X_test, Y_train, Y_test = train_test_split(X_bairros, Y_crimes_one_hot, test_size=0.2, random_state=42)

# 3. Definir o Modelo de Deep Learning
# O modelo terá uma camada de Embedding para os bairros.

# Entrada: ID do Bairro
bairro_input = Input(shape=(1,), name='bairro_input')

# Camada de Embedding: Esta é a camada que nos interessa. Ela transformará o ID do bairro em um vetor denso.
bairro_embedding = Embedding(input_dim=num_bairros, output_dim=embedding_dim, name='bairro_embedding')(bairro_input)

# Flatten para conectar à camada densa
flatten = Flatten()(bairro_embedding)

# Camada Densa (saída): Classificação do tipo de crime
output = Dense(num_crimes, activation='softmax', name='crime_output')(flatten)

# Criar o modelo
model = Model(inputs=bairro_input, outputs=output)

# 4. Compilar e Treinar o Modelo
model.compile(optimizer=Adam(learning_rate=0.001), loss='categorical_crossentropy', metrics=['accuracy'])

print("Iniciando o treinamento do modelo...")
history = model.fit(X_train, Y_train, epochs=20, batch_size=64, validation_data=(X_test, Y_test), verbose=1)
print("Treinamento concluído.")

# 5. Extrair os Embeddings dos Bairros
# Criar um modelo auxiliar que pega a entrada e retorna a saída da camada de embedding
embedding_model = Model(inputs=bairro_input, outputs=model.get_layer('bairro_embedding').output)

# Gerar os embeddings para todos os bairros (usando todos os IDs de 0 a num_bairros-1)
bairro_ids = np.arange(num_bairros)
bairro_embeddings = embedding_model.predict(bairro_ids)

# Os embeddings são 3D (num_bairros, 1, embedding_dim), precisamos de 2D
bairro_embeddings = bairro_embeddings.squeeze()

# 6. Salvar os Embeddings
embeddings_df = pd.DataFrame(bairro_embeddings, index=bairro_classes)
embeddings_df.to_csv('bairro_embeddings.csv', header=False)

print(f"\nEmbeddings de Bairros salvos em 'bairro_embeddings.csv'.")
print(f"Shape dos Embeddings: {bairro_embeddings.shape}")

# Salvar o modelo treinado (opcional, mas útil)
model.save('bairro_crime_embedding_model.h5')
print("Modelo de Embedding salvo em 'bairro_crime_embedding_model.h5'.")
