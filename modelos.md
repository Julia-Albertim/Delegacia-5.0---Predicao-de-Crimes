🤖 Por que 2 Modelos?

O sistema usa dois modelos diferentes porque eles resolvem dois problemas diferentes:

1️⃣ Modelo de Classificação (Random Forest Classifier)
O que faz: Classifica o nível de risco
Entrada: Cidade, bairro, tipo de crime, dia da semana, hora, mês, trimestre
Saída: Uma das 3 classes:

🟢 Baixo Risco (quantidade ≤ 1 crime)
🟡 Médio Risco (quantidade entre 2-3 crimes)
🔴 Alto Risco (quantidade ≥ 4 crimes)

Exemplo:

Python
Input: Recife, Boa Viagem, Roubo, Sábado, 22h
Output: "Alto Risco" (probabilidade 75%)

2️⃣ Modelo de Regressão (Random Forest Regressor)
O que faz: Prevê a quantidade estimada de crimes
Entrada: As mesmas features (cidade, bairro, tipo de crime, etc.)
Saída: Um número contínuo (ex: 2.71 crimes)

Exemplo:

Python
Input: Recife, Boa Viagem, Roubo, Sábado, 22h
Output: 2.71 crimes estimados

🔄 Como eles trabalham juntos?
Quando você faz uma consulta no sistema, ambos os modelos são executados:

Python

# 1. Modelo de Classificação prevê o RISCO
risco = classification_model.predict(features)
# Resultado: "Médio"

# 2. Modelo de Classificação também calcula PROBABILIDADE
probabilidade = classification_model.predict_proba(features)
# Resultado: 59% de chance

# 3. Modelo de Regressão prevê a QUANTIDADE
quantidade = regression_model.predict(features)
# Resultado: 2.71 crimes

Resultado final exibido:

JSON
{
  "crime": "Roubo",
  "risco": "Médio",           // ← Do modelo de Classificação
  "probabilidade": 59.0,       // ← Do modelo de Classificação
  "quantidade_estimada": 2.71  // ← Do modelo de Regressão
}

📊 Diferença entre Classificação e Regressão

| 📊 Aspecto                       | 🟦 Classificação                                | 🟥 Regressão                                     |
|----------------------------------|--------------------------------------------------|--------------------------------------------------|
| **Tipo de saída**               | Categoria (Baixo / Médio / Alto)                | Número contínuo (ex.: 2.71 crimes)              |
| **Pergunta que responde**       | "Qual é o nível de risco?"                      | "Quantos crimes vão ocorrer?"                   |
| **Como interpreta o resultado** | Probabilidade e nível de risco                  | Valor numérico estimado                          |
| **Exemplo de aplicação**        | Badge de risco (cores, alerta visual)           | Estimativa de quantidade de ocorrências         |
| **Métricas usadas**             | Accuracy, Precision, Recall, F1-Score, ROC-AUC  | R², RMSE, MAE, MAPE                              |
| **Onde usaremos no projeto**    | Tela de previsão de risco + dashboard de mapa   | Relatório de previsão de volume de crimes       |
| **Modelos que testaremos**      | XGBoost, Random Forest, SVM                     | XGBoost, Linear Regression, Random Forest Regr. |


💡 Por que isso é útil?

Imagine que você é um comandante da polícia planejando rondas:

Cenário 1:

Risco: Alto 🔴
Probabilidade: 85%

Interpretação: Alta chance de acontecer, mas provavelmente apenas 1 crime. Enviar 1 viatura.

Cenário 2:

Risco: Médio 🟡
Probabilidade: 55%
Quantidade: 4.5 crimes

Interpretação: Chance moderada, mas se acontecer serão vários crimes. Enviar 2-3 viaturas de prontidão.

🔍 Exemplo Real do Sistema

Quando você consulta "Olinda, Casa Caiada, Sábado, 22h", o sistema retorna:
JSON
{
  "crime": "Furto",
  "risco": "Médio",              // ← Classificação
  "probabilidade": 81.0,          // ← Classificação (confiança)
  "quantidade_estimada": 3.04     // ← Regressão
}

Leitura: Em Casa Caiada (Olinda) no sábado às 22h, há 81% de chance de ocorrer Furto, com risco médio e estimativa de 3 furtos.

🎯 Resumo

Classificação → Diz SE vai acontecer e QUAL O RISCO (categorias)
Regressão → Diz QUANTOS crimes vão acontecer (número exato)
Os dois juntos fornecem uma visão completa para tomada de decisão!
Ficou mais claro? Posso explicar alguma parte específica em mais detalhes? 😊