import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from tensorflow.keras.layers import Embedding, Flatten, Input
from tensorflow.keras.models import Model

def gerar_clusterizacao(csv_path="ocorrencias.csv"):

    # ---------------------------------------------------------
    # 1. CARREGANDO O CSV
    # ---------------------------------------------------------
    df = pd.read_csv(csv_path)

    # assume que existe uma coluna "bairro"
    bairros = df["bairro"].astype(str).unique()
    bairro_to_index = {bairro: idx for idx, bairro in enumerate(bairros)}

    df["bairro_index"] = df["bairro"].map(bairro_to_index)

    # ---------------------------------------------------------
    # 2. EMBEDDING (Deep Learning para representar bairros)
    # ---------------------------------------------------------
    input_layer = Input(shape=(1,))
    embedding_layer = Embedding(input_dim=len(bairros), output_dim=4)(input_layer)
    flatten_layer = Flatten()(embedding_layer)
    model = Model(inputs=input_layer, outputs=flatten_layer)

    deep_embeddings = model.predict(df["bairro_index"])

    # normaliza embeddings
    scaler = StandardScaler()
    embeddings_scaled = scaler.fit_transform(deep_embeddings)

    # ---------------------------------------------------------
    # 3. CLUSTERIZAÇÃO (agrupamento)
    # ---------------------------------------------------------
    kmeans = KMeans(n_clusters=4)
    clusters = kmeans.fit_predict(embeddings_scaled)

    df["cluster"] = clusters

    # gera JSON para o frontend
    resultado = (
        df.groupby(["bairro", "cluster"])
        .size()
        .reset_index(name="quantidade")
        .to_dict(orient="records")
    )

    return resultado
