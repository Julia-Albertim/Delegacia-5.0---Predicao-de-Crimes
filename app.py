"""
Delegacia 5.0 - Aplicação Flask
Predição de Crimes em Pernambuco usando Machine Learning
"""

from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import pickle
from datetime import datetime
import os

app = Flask(__name__)

# Carregar modelos e encoders
MODEL_DIR = 'models'

print("🔄 Carregando modelos...")
with open(os.path.join(MODEL_DIR, 'best_classification_model.pkl'), 'rb') as f:
    classification_model = pickle.load(f)

with open(os.path.join(MODEL_DIR, 'best_regression_model.pkl'), 'rb') as f:
    regression_model = pickle.load(f)

with open(os.path.join(MODEL_DIR, 'label_encoders.pkl'), 'rb') as f:
    label_encoders = pickle.load(f)

with open(os.path.join(MODEL_DIR, 'feature_columns.pkl'), 'rb') as f:
    feature_columns = pickle.load(f)

print("✅ Modelos carregados com sucesso!")

# Carregar dados para popular filtros
df_crimes = pd.read_csv('data/crimes_pe.csv')

# Obter listas únicas para os filtros
CIDADES = sorted(df_crimes['cidade'].unique().tolist())
BAIRROS_POR_CIDADE = df_crimes.groupby('cidade')['bairro'].apply(lambda x: sorted(x.unique().tolist())).to_dict()
TIPOS_CRIME = sorted(df_crimes['tipo_crime'].unique().tolist())
DIAS_SEMANA = ['Segunda-feira', 'Terça-feira', 'Quarta-feira', 'Quinta-feira', 'Sexta-feira', 'Sábado', 'Domingo']


@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html', 
                         cidades=CIDADES,
                         tipos_crime=TIPOS_CRIME,
                         dias_semana=DIAS_SEMANA)


@app.route('/api/bairros/<cidade>')
def get_bairros(cidade):
    """Retorna bairros de uma cidade específica"""
    bairros = BAIRROS_POR_CIDADE.get(cidade, [])
    return jsonify(bairros)


@app.route('/api/predict', methods=['POST'])
def predict():
    """
    Endpoint de predição
    Recebe filtros e retorna probabilidades de crimes
    """
    try:
        data = request.json
        
        # Extrair parâmetros
        cidade = data.get('cidade')
        bairro = data.get('bairro', None)
        crimes_selecionados = data.get('crimes', [])
        data_crime = data.get('data', None)
        dia_semana = data.get('dia_semana', None)
        hora = data.get('hora', None)
        
        # Validação: cidade é obrigatória
        if not cidade:
            return jsonify({'error': 'Cidade é obrigatória'}), 400
        
        # Se não especificou bairro, usar o primeiro da cidade
        if not bairro:
            bairro = BAIRROS_POR_CIDADE[cidade][0]
        
        # Se não especificou dia da semana e tem data, extrair dia da semana
        if data_crime and not dia_semana:
            dt = datetime.strptime(data_crime, '%Y-%m-%d')
            dia_semana = DIAS_SEMANA[dt.weekday()]
        elif not dia_semana:
            dia_semana = 'Segunda-feira'  # Default
        
        # Se não especificou hora, usar 12h como default
        if hora is None:
            hora = 12
        
        # Extrair mês e trimestre
        if data_crime:
            dt = datetime.strptime(data_crime, '%Y-%m-%d')
            mes = dt.month
            trimestre = (mes - 1) // 3 + 1
        else:
            mes = datetime.now().month
            trimestre = (mes - 1) // 3 + 1
        
        # Se não especificou crimes, calcular para todos
        if not crimes_selecionados:
            crimes_selecionados = TIPOS_CRIME
        
        # Calcular probabilidades para cada crime
        resultados = []
        
        for tipo_crime in crimes_selecionados:
            # Preparar features
            features = {
                'cidade_encoded': label_encoders['cidade'].transform([cidade])[0],
                'bairro_encoded': label_encoders['bairro'].transform([bairro])[0],
                'tipo_crime_encoded': label_encoders['tipo_crime'].transform([tipo_crime])[0],
                'dia_semana_encoded': label_encoders['dia_semana'].transform([dia_semana])[0],
                'hora': int(hora),
                'mes': mes,
                'trimestre': trimestre
            }
            
            # Criar DataFrame com features na ordem correta
            X = pd.DataFrame([features])[feature_columns]
            
            # Predição de classificação (risco)
            risco_encoded = classification_model.predict(X)[0]
            risco = label_encoders['risco'].inverse_transform([risco_encoded])[0]
            
            # Predição de probabilidade
            proba = classification_model.predict_proba(X)[0]
            probabilidade_max = float(max(proba) * 100)
            
            # Predição de quantidade (regressão)
            quantidade_pred = float(regression_model.predict(X)[0])
            
            resultados.append({
                'crime': tipo_crime,
                'risco': risco,
                'probabilidade': round(probabilidade_max, 2),
                'quantidade_estimada': round(quantidade_pred, 2)
            })
        
        # Ordenar por probabilidade (maior para menor)
        resultados = sorted(resultados, key=lambda x: x['probabilidade'], reverse=True)
        
        # Preparar resposta
        response = {
            'success': True,
            'filtros': {
                'cidade': cidade,
                'bairro': bairro,
                'dia_semana': dia_semana,
                'hora': hora,
                'mes': mes
            },
            'resultados': resultados,
            'total_crimes_analisados': len(resultados)
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/stats')
def get_stats():
    """Retorna estatísticas gerais do dataset"""
    stats = {
        'total_registros': len(df_crimes),
        'total_cidades': len(CIDADES),
        'total_bairros': sum(len(b) for b in BAIRROS_POR_CIDADE.values()),
        'total_tipos_crime': len(TIPOS_CRIME),
        'periodo': {
            'inicio': df_crimes['data'].min(),
            'fim': df_crimes['data'].max()
        },
        'crimes_mais_comuns': df_crimes['tipo_crime'].value_counts().head(5).to_dict()
    }
    return jsonify(stats)


if __name__ == '__main__':
    print("="*60)
    print("🚔 DELEGACIA 5.0 - Sistema de Predição de Crimes")
    print("="*60)
    print(f"📊 Cidades: {len(CIDADES)}")
    print(f"🏘️  Bairros: {sum(len(b) for b in BAIRROS_POR_CIDADE.values())}")
    print(f"🔍 Tipos de Crime: {len(TIPOS_CRIME)}")
    print("="*60)
    print("🌐 Servidor iniciando...")
    print("="*60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
