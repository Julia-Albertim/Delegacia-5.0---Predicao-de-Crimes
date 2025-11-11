# 🚔 Delegacia 5.0 - Sistema de Predição de Crimes

Sistema inteligente de predição de risco e probabilidade de crimes em Pernambuco, desenvolvido com **Machine Learning** (Python/Flask) e interface web moderna (HTML/CSS/JavaScript).

---

## 📋 Índice

- [Sobre o Projeto](#sobre-o-projeto)
- [Funcionalidades](#funcionalidades)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Instalação](#instalação)
- [Como Usar](#como-usar)
- [API Endpoints](#api-endpoints)
- [Modelos de Machine Learning](#modelos-de-machine-learning)
- [Screenshots](#screenshots)
- [Contribuição](#contribuição)

---

## 🎯 Sobre o Projeto

O **Delegacia 5.0** é uma aplicação web que utiliza técnicas avançadas de Machine Learning para prever o risco e a probabilidade de ocorrência de crimes nas principais cidades de Pernambuco: **Recife**, **Olinda** e **Jaboatão dos Guararapes**.

O sistema foi desenvolvido para auxiliar a **Polícia Civil de Pernambuco** na tomada de decisões estratégicas, permitindo:

- Identificar áreas de maior risco
- Prever tipos de crimes mais prováveis
- Otimizar rondas policiais
- Alocar recursos de forma mais eficiente

---

## ✨ Funcionalidades

### 🔍 Filtros Inteligentes

- **Cidade** (obrigatório): Recife, Olinda ou Jaboatão dos Guararapes
- **Bairro** (opcional): Seleção dinâmica baseada na cidade escolhida
- **Tipo de Crime** (opcional): Multi-seleção de crimes ou análise de todos
- **Data** (opcional): Análise para data específica
- **Dia da Semana** (opcional): Previsão por dia da semana
- **Hora** (opcional): Slider para selecionar horário (0-23h)

### 📊 Resultados e Visualizações

- **Ranking de Crimes**: Tabela ordenada por probabilidade
- **Nível de Risco**: Classificação em Baixo, Médio ou Alto
- **Probabilidade**: Percentual de ocorrência de cada crime
- **Quantidade Estimada**: Predição do número de ocorrências
- **Gráfico de Barras**: Probabilidade por tipo de crime
- **Gráfico de Pizza**: Distribuição de níveis de risco

---

## 🛠️ Tecnologias Utilizadas

### Backend

- **Python 3.11**
- **Flask** - Framework web
- **scikit-learn** - Machine Learning
- **pandas** - Manipulação de dados
- **numpy** - Computação numérica
- **pickle** - Serialização de modelos

### Frontend

- **HTML5**
- **CSS3**
- **JavaScript (ES6+)**
- **Bootstrap 5** - Framework CSS
- **Chart.js** - Gráficos interativos
- **Bootstrap Icons** - Ícones

### Machine Learning

- **Modelos de Classificação**:
  - Logistic Regression
  - Random Forest Classifier ⭐ (melhor F1-Score: 0.4083)
  - Support Vector Machine (SVM)

- **Modelos de Regressão**:
  - Linear Regression
  - Random Forest Regressor ⭐ (melhor R²: 0.2513)
  - XGBoost Regressor

---

## 📁 Estrutura do Projeto

```
delegacia_5_0/
│
├── app.py                      # Aplicação Flask principal
├── generate_data.py            # Script para gerar dados simulados
├── requirements.txt            # Dependências Python
├── README.md                   # Documentação
├── todo.md                     # Lista de tarefas do projeto
│
├── data/
│   └── crimes_pe.csv          # Dataset de crimes (5000 registros)
│
├── models/
│   ├── best_classification_model.pkl  # Modelo de classificação treinado
│   ├── best_regression_model.pkl      # Modelo de regressão treinado
│   ├── label_encoders.pkl             # Encoders para variáveis categóricas
│   └── feature_columns.pkl            # Lista de features utilizadas
│
├── notebooks/
│   ├── 01_eda_analise_exploratoria.ipynb    # Análise exploratória de dados
│   └── 02_modelos_ml_comparacao.ipynb       # Comparação de modelos ML
│
├── static/
│   ├── css/
│   │   └── style.css          # Estilos customizados
│   └── js/
│       ├── main.js            # JavaScript principal
│       └── prediction.js      # Lógica de predições e gráficos
│
└── templates/
    ├── base.html              # Template base
    └── index.html             # Página principal
```

---

## 🚀 Instalação

### Pré-requisitos

- Python 3.11 ou superior
- pip (gerenciador de pacotes Python)

### Passo a Passo

1. **Clone o repositório** (ou extraia os arquivos):

```bash
cd delegacia_5_0
```

2. **Instale as dependências**:

```bash
pip3 install -r requirements.txt
```

Ou instale manualmente:

```bash
pip3 install Flask pandas numpy scikit-learn matplotlib seaborn
```

3. **Verifique os modelos treinados**:

Os modelos já estão treinados e salvos na pasta `models/`. Se precisar retreiná-los:

```bash
python3 generate_data.py  # Gera novos dados
# Execute o notebook 02_modelos_ml_comparacao.ipynb para retreinar
```

4. **Inicie o servidor**:

```bash
python3 app.py
```

5. **Acesse a aplicação**:

Abra o navegador e acesse: **http://localhost:5000**

---

## 💡 Como Usar

### Interface Web

1. **Selecione a Cidade** (obrigatório)
2. **Escolha o Bairro** (opcional - carrega automaticamente após selecionar cidade)
3. **Selecione Tipos de Crime** (opcional - deixe vazio para analisar todos)
4. **Defina Data ou Dia da Semana** (opcional)
5. **Ajuste o Horário** usando o slider (opcional)
6. Clique em **"Analisar Risco de Crimes"**

### Interpretação dos Resultados

- **Risco Baixo** (verde): Probabilidade ≤ 20%
- **Risco Médio** (amarelo): Probabilidade entre 21-55%
- **Risco Alto** (vermelho): Probabilidade ≥ 56%

---

## 🔌 API Endpoints

### POST `/api/predict`

Realiza predição de crimes com base nos filtros.

**Request Body**:
```json
{
  "cidade": "Recife",
  "bairro": "Boa Viagem",
  "crimes": ["Roubo", "Furto"],
  "data": "2024-11-10",
  "dia_semana": "Sábado",
  "hora": 20
}
```

**Response**:
```json
{
  "success": true,
  "filtros": {
    "cidade": "Recife",
    "bairro": "Boa Viagem",
    "dia_semana": "Sábado",
    "hora": 20,
    "mes": 11
  },
  "resultados": [
    {
      "crime": "Roubo",
      "risco": "Médio",
      "probabilidade": 59.0,
      "quantidade_estimada": 2.71
    }
  ],
  "total_crimes_analisados": 1
}
```

### GET `/api/bairros/<cidade>`

Retorna lista de bairros de uma cidade.

**Exemplo**: `/api/bairros/Recife`

**Response**:
```json
["Aflitos", "Afogados", "Boa Viagem", "Casa Forte", ...]
```

### GET `/api/stats`

Retorna estatísticas gerais do dataset.

**Response**:
```json
{
  "total_registros": 5000,
  "total_cidades": 3,
  "total_bairros": 52,
  "total_tipos_crime": 9,
  "periodo": {
    "inicio": "2023-01-01",
    "fim": "2024-12-31"
  },
  "crimes_mais_comuns": {
    "Furto": 1275,
    "Roubo": 1007,
    "Furto de veículo": 580
  }
}
```

---

## 🤖 Modelos de Machine Learning

### Processo de Desenvolvimento

1. **Análise Exploratória de Dados (EDA)**
   - Distribuição de crimes por cidade, bairro, tipo
   - Análise temporal (dia da semana, hora)
   - Identificação de padrões

2. **Feature Engineering**
   - Encoding de variáveis categóricas
   - Extração de features temporais (mês, trimestre)
   - Criação de variável target de risco

3. **Treinamento e Comparação**
   - 3 modelos de classificação testados
   - 3 modelos de regressão testados
   - Seleção baseada em métricas (F1-Score, R²)

### Métricas dos Modelos

#### Classificação (Predição de Risco)

| Modelo | F1-Score | Accuracy |
|--------|----------|----------|
| Logistic Regression | 0.2648 | - |
| **Random Forest** ⭐ | **0.4083** | - |
| SVM | 0.2648 | - |

#### Regressão (Predição de Quantidade)

| Modelo | R² | RMSE | MAE |
|--------|-----|------|-----|
| Linear Regression | -0.0040 | - | - |
| **Random Forest** ⭐ | **0.2513** | - | - |
| XGBoost | - | - | - |

---

## 📸 Screenshots

### Página Principal
Interface com formulário de filtros e design moderno usando Bootstrap 5.

### Resultados
Tabela de ranking, gráfico de barras e gráfico de pizza exibindo as predições.

---

## 🤝 Contribuição

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request

---

## 📝 Licença

Este projeto foi desenvolvido para fins educacionais e de demonstração.

---

## 👥 Autores

Desenvolvido para a **Polícia Civil de Pernambuco** como parte do projeto **Delegacia 5.0**.

---

## 📞 Suporte

Para dúvidas ou sugestões, entre em contato através dos issues do projeto.

---

**⚠️ Nota**: Os dados utilizados neste projeto são **simulados** e gerados aleatoriamente para fins de demonstração. Para uso em produção, utilize dados reais da Polícia Civil.

---

<div align="center">
  <strong>🚔 Delegacia 5.0 - Tecnologia a serviço da segurança pública</strong>
</div>
