"""
Script para gerar dados simulados de crimes em Pernambuco
Gera um CSV com dados realistas para treinamento dos modelos de ML
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Configurar seed para reprodutibilidade
np.random.seed(42)
random.seed(42)

# Definir dados conforme especificação do projeto
cidades_bairros = {
    "Jaboatão dos Guararapes": ["Cavaleiro", "Sucupira", "Jardim Jordão", "Barra de Jangada", 
                                 "Prazeres", "Curado", "Vila Rica", "Guararapes", "Piedade", 
                                 "Candeias", "Comportas", "Muribeca"],
    "Olinda": ["Sítio Novo", "Águas Compridas", "Alto da Sé", "Jardim Atlântico", 
               "Peixinhos", "Fragoso", "Bairro Novo", "Sapucaia", "Varadouro", 
               "Casa Caiada", "Rio Doce", "Ouro Preto"],
    "Recife": ["Centro", "Graças", "Ibura", "Coelhos", "Sancho", "Parnamirim", 
               "Madalena", "São José", "Boa Viagem", "Ilha do Leite", "Pina", 
               "Imbiribeira", "Santo Antônio", "Estância", "Boa Vista", "Aflitos", 
               "Varzea", "Afogados", "Casa Forte", "Encruzilhada", "Jardim São Paulo", 
               "Tejipió", "Totó", "Cordeiro", "Caxangá", "Engenho do Meio", "Areias", "Torre"]
}

tipos_crime = ["Latrocínio", "Tráfico", "Homicídio", "Furto de veículo", "Furto", 
               "Invasão de propriedade", "Estupro", "Roubo", "Lesão corporal"]

status_crime = ["Investigação", "Em andamento", "Concluída", "Arquivada"]

dias_semana = ["Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira", 
               "Sexta-feira", "Sábado", "Domingo"]

# Gerar 5000 registros de crimes
n_registros = 5000

dados = []

# Data inicial: 01/01/2023
data_inicial = datetime(2023, 1, 1)

for i in range(n_registros):
    # Selecionar cidade e bairro
    cidade = random.choice(list(cidades_bairros.keys()))
    bairro = random.choice(cidades_bairros[cidade])
    
    # Selecionar tipo de crime com distribuição não uniforme
    # Crimes mais comuns: Furto, Roubo, Lesão corporal
    # Crimes menos comuns: Latrocínio, Homicídio, Estupro
    pesos_crimes = [0.05, 0.08, 0.06, 0.12, 0.25, 0.10, 0.04, 0.20, 0.10]
    tipo_crime = random.choices(tipos_crime, weights=pesos_crimes)[0]
    
    # Gerar data aleatória nos últimos 2 anos
    dias_aleatorios = random.randint(0, 730)
    data_crime = data_inicial + timedelta(days=dias_aleatorios)
    
    # Extrair informações da data
    dia_semana = dias_semana[data_crime.weekday()]
    
    # Gerar hora (crimes mais frequentes à noite: 18h-23h)
    if random.random() < 0.4:  # 40% dos crimes à noite
        hora = random.randint(18, 23)
    else:
        hora = random.randint(0, 23)
    
    # Status do crime
    status = random.choice(status_crime)
    
    # Quantidade de crimes (para regressão) - baseado no tipo
    if tipo_crime in ["Furto", "Roubo", "Lesão corporal"]:
        quantidade = random.randint(1, 5)
    else:
        quantidade = random.randint(1, 2)
    
    dados.append({
        'cidade': cidade,
        'bairro': bairro,
        'tipo_crime': tipo_crime,
        'data': data_crime.strftime('%Y-%m-%d'),
        'dia_semana': dia_semana,
        'hora': hora,
        'status_crime': status,
        'quantidade': quantidade
    })

# Criar DataFrame
df = pd.DataFrame(dados)

# Salvar como CSV
output_path = '/home/ubuntu/delegacia_5_0/data/crimes_pe.csv'
df.to_csv(output_path, index=False, encoding='utf-8')

print(f"✅ Dados gerados com sucesso!")
print(f"📊 Total de registros: {len(df)}")
print(f"📁 Arquivo salvo em: {output_path}")
print(f"\n📈 Distribuição por cidade:")
print(df['cidade'].value_counts())
print(f"\n🔍 Distribuição por tipo de crime:")
print(df['tipo_crime'].value_counts())
