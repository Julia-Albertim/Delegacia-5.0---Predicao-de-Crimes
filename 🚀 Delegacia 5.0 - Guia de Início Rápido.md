# 🚀 Delegacia 5.0 - Guia de Início Rápido

## Instalação e Execução em 3 Passos

### 1️⃣ Instalar Dependências

```bash
cd delegacia_5_0
pip3 install Flask pandas numpy scikit-learn
```

### 2️⃣ Iniciar o Servidor

```bash
python3 app.py
```

Você verá:
```
============================================================
🚔 DELEGACIA 5.0 - Sistema de Predição de Crimes
============================================================
📊 Cidades: 3
🏘️  Bairros: 52
🔍 Tipos de Crime: 9
============================================================
🌐 Servidor iniciando...
============================================================
 * Running on http://127.0.0.1:5000
```

### 3️⃣ Acessar a Aplicação

Abra seu navegador e acesse:

```
http://localhost:5000
```

---

## 🧪 Testar a API (Opcional)

### Teste 1: Predição Simples

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"cidade":"Recife","hora":20}'
```

### Teste 2: Predição com Filtros

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "cidade": "Olinda",
    "bairro": "Casa Caiada",
    "crimes": ["Roubo", "Furto"],
    "dia_semana": "Sábado",
    "hora": 22
  }'
```

### Teste 3: Estatísticas

```bash
curl http://localhost:5000/api/stats
```

---

## 📊 Estrutura de Dados

### Dataset
- **5000 registros** de crimes simulados
- **3 cidades**: Recife, Olinda, Jaboatão dos Guararapes
- **52 bairros** no total
- **9 tipos de crime**
- **Período**: 2023-01-01 a 2024-12-31

### Modelos Treinados
- ✅ Random Forest Classifier (F1-Score: 0.4083)
- ✅ Random Forest Regressor (R²: 0.2513)

---

## 🎯 Como Usar a Interface

1. Selecione a **Cidade** (obrigatório)
2. Escolha o **Bairro** (opcional)
3. Selecione **Tipos de Crime** ou deixe vazio para todos
4. Defina **Data/Dia da Semana** (opcional)
5. Ajuste o **Horário** com o slider
6. Clique em **"Analisar Risco de Crimes"**

---

## 🔧 Solução de Problemas

### Erro: "ModuleNotFoundError: No module named 'sklearn'"

```bash
pip3 install scikit-learn
```

### Erro: "Address already in use"

```bash
# Matar processo na porta 5000
lsof -ti:5000 | xargs kill -9

# Ou usar outra porta
python3 app.py --port 5001
```

### Erro ao carregar modelos

```bash
# Retreinar modelos
python3 generate_data.py
# Execute o notebook 02_modelos_ml_comparacao.ipynb
```

---

## 📚 Documentação Completa

- **README.md** - Documentação completa do projeto
- **API_DOCUMENTATION.md** - Documentação detalhada da API
- **todo.md** - Lista de tarefas e progresso do projeto

---

## 🎉 Pronto!

Agora você pode começar a usar o **Delegacia 5.0** para prever crimes em Pernambuco!

Para mais informações, consulte o **README.md**.
