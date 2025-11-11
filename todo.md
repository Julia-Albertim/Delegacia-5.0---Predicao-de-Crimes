# Delegacia 5.0 - Lista de Tarefas

## Fase 1: Estrutura e Dados
- [x] Criar estrutura de diretórios do projeto
- [x] Criar arquivo requirements.txt com dependências Python
- [x] Gerar dados CSV simulados com crimes de PE (Recife, Olinda, Jaboatão)
- [x] Criar arquivo .gitignore

## Fase 2: Machine Learning (Notebooks)
- [x] Notebook: Análise Exploratória de Dados (EDA)
- [x] Notebook: Pré-processamento e feature engineering
- [x] Implementar 3 modelos de Classificação (Logistic Regression, Random Forest, SVM)
- [x] Implementar 3 modelos de Regressão (Linear Regression, Random Forest, XGBoost)
- [x] Comparar métricas e selecionar melhor modelo
- [x] Exportar melhor modelo como .pkl

## Fase 3: Backend Flask
- [x] Criar app.py com Flask
- [x] Implementar rota principal (/)
- [x] Implementar endpoint /predict para predições
- [x] Carregar modelo treinado no backend
- [x] Implementar lógica de filtros (cidade, bairro, crime, data, hora)

## Fase 4: Frontend HTML/CSS/JS
- [x] Criar template base.html
- [x] Criar página index.html com formulário de filtros
- [x] Estilizar com CSS/Bootstrap
- [x] Implementar JavaScript para chamadas AJAX ao /predict
- [x] Integrar Chart.js para visualizações
- [x] Exibir probabilidades e ranking de crimes

## Fase 5: Testes e Validação
- [x] Testar todos os filtros
- [x] Validar predições com diferentes combinações
- [x] Verificar responsividade da interface
- [x] Testar tratamento de erros

## Fase 6: Documentação
- [x] Criar README.md com instruções de uso
- [x] Documentar estrutura do projeto
- [x] Documentar endpoints da API
- [x] Criar guia de instalação
