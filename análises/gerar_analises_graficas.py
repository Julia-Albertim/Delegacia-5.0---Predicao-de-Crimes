#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Delegacia 5.0 - Análises Gráficas
Gera 4 gráficos de análise baseados no CSV de ocorrências
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 11
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 12

# Cores personalizadas
CORES = {
    'primary': '#0d6efd',
    'success': '#198754',
    'danger': '#dc3545',
    'warning': '#ffc107',
    'info': '#0dcaf0',
    'purple': '#6f42c1',
    'orange': '#fd7e14'
}

def carregar_dados():
    """Carrega o CSV de crimes"""
    print("📊 Carregando dados...")
    df = pd.read_csv('data/crimes_pe.csv')
    df['data'] = pd.to_datetime(df['data'])
    print(f"✅ {len(df)} registros carregados\n")
    return df

def analise_1_furto_dia_semana(df):
    """Análise 1: Quantidade de Furto por Dia da Semana"""
    print("📈 Análise 1: Furto por Dia da Semana")
    
    # Filtrar apenas furtos
    df_furto = df[df['tipo_crime'] == 'Furto'].copy()
    
    # Ordenar dias da semana
    ordem_dias = ['Segunda-feira', 'Terça-feira', 'Quarta-feira', 
                  'Quinta-feira', 'Sexta-feira', 'Sábado', 'Domingo']
    
    # Contar por dia da semana
    contagem = df_furto['dia_semana'].value_counts().reindex(ordem_dias, fill_value=0)
    
    # Criar gráfico
    fig, ax = plt.subplots(figsize=(12, 6))
    bars = ax.bar(range(len(contagem)), contagem.values, 
                   color=[CORES['primary'], CORES['info'], CORES['success'], 
                          CORES['warning'], CORES['orange'], CORES['danger'], CORES['purple']])
    
    ax.set_xlabel('Dia da Semana', fontweight='bold')
    ax.set_ylabel('Quantidade de Furtos', fontweight='bold')
    ax.set_title('Quantidade de Furtos por Dia da Semana', fontweight='bold', fontsize=16)
    ax.set_xticks(range(len(contagem)))
    ax.set_xticklabels(contagem.index, rotation=45, ha='right')
    ax.grid(axis='y', alpha=0.3)
    
    # Adicionar valores nas barras
    for i, (bar, value) in enumerate(zip(bars, contagem.values)):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(value)}',
                ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('analises_graficas/01_furto_por_dia_semana.png', dpi=300, bbox_inches='tight')
    print(f"   ✅ Gráfico salvo: analises_graficas/01_furto_por_dia_semana.png")
    print(f"   📊 Total de furtos: {contagem.sum()}")
    print(f"   📅 Dia com mais furtos: {contagem.idxmax()} ({contagem.max()} furtos)\n")
    plt.close()

def analise_2_estupro_dia_semana(df):
    """Análise 2: Quantidade de Estupro por Dia da Semana"""
    print("📈 Análise 2: Estupro por Dia da Semana")
    
    # Filtrar apenas estupros
    df_estupro = df[df['tipo_crime'] == 'Estupro'].copy()
    
    # Ordenar dias da semana
    ordem_dias = ['Segunda-feira', 'Terça-feira', 'Quarta-feira', 
                  'Quinta-feira', 'Sexta-feira', 'Sábado', 'Domingo']
    
    # Contar por dia da semana
    contagem = df_estupro['dia_semana'].value_counts().reindex(ordem_dias, fill_value=0)
    
    # Criar gráfico
    fig, ax = plt.subplots(figsize=(12, 6))
    bars = ax.bar(range(len(contagem)), contagem.values, 
                   color=[CORES['danger'], CORES['orange'], CORES['warning'], 
                          CORES['success'], CORES['info'], CORES['primary'], CORES['purple']])
    
    ax.set_xlabel('Dia da Semana', fontweight='bold')
    ax.set_ylabel('Quantidade de Estupros', fontweight='bold')
    ax.set_title('Quantidade de Estupros por Dia da Semana', fontweight='bold', fontsize=16)
    ax.set_xticks(range(len(contagem)))
    ax.set_xticklabels(contagem.index, rotation=45, ha='right')
    ax.grid(axis='y', alpha=0.3)
    
    # Adicionar valores nas barras
    for i, (bar, value) in enumerate(zip(bars, contagem.values)):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(value)}',
                ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('analises_graficas/02_estupro_por_dia_semana.png', dpi=300, bbox_inches='tight')
    print(f"   ✅ Gráfico salvo: analises_graficas/02_estupro_por_dia_semana.png")
    print(f"   📊 Total de estupros: {contagem.sum()}")
    print(f"   📅 Dia com mais estupros: {contagem.idxmax()} ({contagem.max()} casos)\n")
    plt.close()

def analise_3_furto_veiculo_horario(df):
    """Análise 3: Quantidade de Furto de Veículo por Horário"""
    print("📈 Análise 3: Furto de Veículo por Horário")
    
    # Filtrar apenas furtos de veículo
    df_furto_veiculo = df[df['tipo_crime'] == 'Furto de veículo'].copy()
    
    # Contar por hora
    contagem = df_furto_veiculo['hora'].value_counts().sort_index()
    
    # Garantir todas as horas (0-23)
    todas_horas = pd.Series(0, index=range(24))
    contagem = contagem.reindex(range(24), fill_value=0)
    
    # Criar gráfico de linha
    fig, ax = plt.subplots(figsize=(14, 6))
    
    # Linha principal
    ax.plot(contagem.index, contagem.values, 
            marker='o', linewidth=2.5, markersize=8, 
            color=CORES['danger'], label='Furtos de Veículo')
    
    # Área preenchida
    ax.fill_between(contagem.index, contagem.values, alpha=0.3, color=CORES['danger'])
    
    ax.set_xlabel('Hora do Dia', fontweight='bold')
    ax.set_ylabel('Quantidade de Furtos de Veículo', fontweight='bold')
    ax.set_title('Quantidade de Furtos de Veículo por Horário', fontweight='bold', fontsize=16)
    ax.set_xticks(range(0, 24, 2))
    ax.set_xticklabels([f'{h}h' for h in range(0, 24, 2)])
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper right')
    
    # Destacar horário de pico
    hora_pico = contagem.idxmax()
    valor_pico = contagem.max()
    ax.annotate(f'Pico: {hora_pico}h\n({int(valor_pico)} furtos)',
                xy=(hora_pico, valor_pico),
                xytext=(hora_pico + 2, valor_pico + 5),
                arrowprops=dict(arrowstyle='->', color='red', lw=2),
                fontsize=11, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))
    
    plt.tight_layout()
    plt.savefig('analises_graficas/03_furto_veiculo_por_horario.png', dpi=300, bbox_inches='tight')
    print(f"   ✅ Gráfico salvo: analises_graficas/03_furto_veiculo_por_horario.png")
    print(f"   📊 Total de furtos de veículo: {contagem.sum()}")
    print(f"   ⏰ Horário de pico: {hora_pico}h ({int(valor_pico)} furtos)\n")
    plt.close()

def analise_4_lesao_corporal_hora(df):
    """Análise 4: Quantidade de Lesão Corporal por Hora"""
    print("📈 Análise 4: Lesão Corporal por Hora")
    
    # Filtrar apenas lesões corporais
    df_lesao = df[df['tipo_crime'] == 'Lesão corporal'].copy()
    
    # Contar por hora
    contagem = df_lesao['hora'].value_counts().sort_index()
    contagem = contagem.reindex(range(24), fill_value=0)
    
    # Criar gráfico de linha com área
    fig, ax = plt.subplots(figsize=(14, 6))
    
    # Linha principal
    ax.plot(contagem.index, contagem.values, 
            marker='s', linewidth=2.5, markersize=8, 
            color=CORES['warning'], label='Lesões Corporais')
    
    # Área preenchida
    ax.fill_between(contagem.index, contagem.values, alpha=0.3, color=CORES['warning'])
    
    ax.set_xlabel('Hora do Dia', fontweight='bold')
    ax.set_ylabel('Quantidade de Lesões Corporais', fontweight='bold')
    ax.set_title('Quantidade de Lesões Corporais por Hora', fontweight='bold', fontsize=16)
    ax.set_xticks(range(0, 24, 2))
    ax.set_xticklabels([f'{h}h' for h in range(0, 24, 2)])
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper right')
    
    # Destacar horário de pico
    hora_pico = contagem.idxmax()
    valor_pico = contagem.max()
    ax.annotate(f'Pico: {hora_pico}h\n({int(valor_pico)} casos)',
                xy=(hora_pico, valor_pico),
                xytext=(hora_pico + 2, valor_pico + 3),
                arrowprops=dict(arrowstyle='->', color='red', lw=2),
                fontsize=11, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='lightblue', alpha=0.7))
    
    plt.tight_layout()
    plt.savefig('analises_graficas/04_lesao_corporal_por_hora.png', dpi=300, bbox_inches='tight')
    print(f"   ✅ Gráfico salvo: analises_graficas/04_lesao_corporal_por_hora.png")
    print(f"   📊 Total de lesões corporais: {contagem.sum()}")
    print(f"   ⏰ Horário de pico: {hora_pico}h ({int(valor_pico)} casos)\n")
    plt.close()

def main():
    """Função principal"""
    print("=" * 60)
    print("🚔 DELEGACIA 5.0 - ANÁLISES GRÁFICAS")
    print("=" * 60)
    print()
    
    # Carregar dados
    df = carregar_dados()
    
    # Executar análises
    analise_1_furto_dia_semana(df)
    analise_2_estupro_dia_semana(df)
    analise_3_furto_veiculo_horario(df)
    analise_4_lesao_corporal_hora(df)
    
    print("=" * 60)
    print("✅ TODAS AS ANÁLISES CONCLUÍDAS!")
    print("=" * 60)
    print()
    print("📁 Gráficos salvos em: analises_graficas/")
    print("   - 01_furto_por_dia_semana.png")
    print("   - 02_estupro_por_dia_semana.png")
    print("   - 03_furto_veiculo_por_horario.png")
    print("   - 04_lesao_corporal_por_hora.png")
    print()

if __name__ == "__main__":
    main()
