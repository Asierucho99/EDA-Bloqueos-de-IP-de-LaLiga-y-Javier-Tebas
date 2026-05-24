import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
import os
import locale
locale.setlocale(locale.LC_TIME, 'es_ES.UTF-8')

# Crear carpeta img si no existe
os.makedirs('img', exist_ok=True)


def grafico_evolucion_diaria(df):
    """
    Gráfico de línea con la evolución diaria de bloqueos.
    """
    bloqueos_por_dia = df[df['Bloqueado'] == True].groupby(df['Fecha_hora'].dt.date).size().reset_index()
    bloqueos_por_dia.columns = ['Fecha', 'Bloqueos']
    bloqueos_por_dia['Fecha'] = pd.to_datetime(bloqueos_por_dia['Fecha'])

    fig, ax = plt.subplots(figsize=(16, 5))
    sns.lineplot(data=bloqueos_por_dia, x='Fecha', y='Bloqueos', color='crimson', linewidth=2, ax=ax)
    ax.fill_between(bloqueos_por_dia['Fecha'], bloqueos_por_dia['Bloqueos'], color='crimson', alpha=0.3)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=7))
    plt.xticks(rotation=45)
    ax.axvline(pd.Timestamp('2026-04-24'), color='orange', linestyle='--', linewidth=1.5, label='Inicio bloqueos masivos')
    ax.text(pd.Timestamp('2026-04-24'), bloqueos_por_dia['Bloqueos'].max() * 0.9, '24 Abr\nInicio bloqueos\nmasivos', color='black', fontsize=14)
    ax.legend()
    sns.despine()
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    ax.set_title('Evolución diaria de bloqueos de IPs (Mar-May 2026)', fontsize=14, pad=15)
    ax.set_xlabel('Fecha')
    ax.set_ylabel('Nº de bloqueos')
    plt.tight_layout()
    plt.savefig('img/evolucion_diaria.png', dpi=150, bbox_inches='tight')
    plt.show()


def grafico_heatmap_semana(df):
    """
    Heatmap de bloqueos por hora para la semana del 29 abril al 6 mayo.
    """
    semana_intensa = df[
        (df['Fecha_hora'] >= '2026-04-29') &
        (df['Fecha_hora'] <= '2026-05-06') &
        (df['Bloqueado'] == True)
    ]
    heatmap_semana = semana_intensa.groupby([
        semana_intensa['Fecha_hora'].dt.date,
        semana_intensa['Hora']
    ]).size().reset_index()
    heatmap_semana.columns = ['Fecha', 'Hora', 'Bloqueos']
    pivot_semana = heatmap_semana.pivot_table(index='Hora', columns='Fecha', values='Bloqueos', aggfunc='sum').fillna(0)

    fig, ax = plt.subplots(figsize=(12, 8))
    sns.heatmap(pivot_semana, cmap='Reds', linewidths=0.5, annot=False, ax=ax, cbar_kws={'label': 'Nº de bloqueos'})
    ax.set_title('Heatmap de bloqueos por hora (29 Abr - 6 May 2026)', fontsize=14, pad=15)
    ax.set_xlabel('Fecha')
    ax.set_ylabel('Hora del día')
    plt.tight_layout()
    plt.savefig('img/heatmap_semana.png', dpi=150, bbox_inches='tight')
    plt.show()


def grafico_horas_2mayo(df):
    """
    Gráfico de barras con los bloqueos por hora del 2 de mayo.
    """
    dia_2_mayo = df[
        (df['Fecha_hora'].dt.date == pd.Timestamp('2026-05-02').date()) &
        (df['Bloqueado'] == True)
    ]
    bloqueos_por_hora = dia_2_mayo.groupby('Hora').size().reset_index()
    bloqueos_por_hora.columns = ['Hora', 'Bloqueos']

    fig, ax = plt.subplots(figsize=(12, 5))
    sns.barplot(data=bloqueos_por_hora, x='Hora', y='Bloqueos', color='crimson', ax=ax)
    ax.set_title('Bloqueos por hora del día - 2 de Mayo 2026', fontsize=14, pad=15)
    ax.set_xlabel('Hora del día')
    ax.set_ylabel('Nº de bloqueos')
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    sns.despine()
    plt.tight_layout()
    plt.savefig('img/horas_2mayo.png', dpi=150, bbox_inches='tight')
    plt.show()


def grafico_proveedores_2mayo(df):
    """
    Gráfico de barras con los proveedores más afectados el 2 de mayo.
    """
    dia_2_mayo = df[
        (df['Fecha_hora'].dt.date == pd.Timestamp('2026-05-02').date()) &
        (df['Bloqueado'] == True)
    ]
    bloqueos_proveedor = dia_2_mayo.groupby('Proveedor').size().reset_index()
    bloqueos_proveedor.columns = ['Proveedor', 'Bloqueos']
    bloqueos_proveedor = bloqueos_proveedor.sort_values('Bloqueos', ascending=False)

    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(data=bloqueos_proveedor, x='Proveedor', y='Bloqueos', palette='Reds_r', ax=ax)
    ax.set_title('Proveedores más afectados - 2 de Mayo 2026', fontsize=14, pad=15)
    ax.set_xlabel('Proveedor')
    ax.set_ylabel('Nº de IPs bloqueadas')
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    sns.despine()
    plt.tight_layout()
    plt.savefig('img/proveedores_2mayo.png', dpi=150, bbox_inches='tight')
    plt.show()


def grafico_top10_ips(df):
    """
    Gráfico de barras con el top 10 de IPs más bloqueadas.
    """
    bloqueos_por_ip = df[df['Bloqueado'] == True].groupby('IP').size().reset_index()
    bloqueos_por_ip.columns = ['IP', 'Veces_bloqueada']
    top10_ips = bloqueos_por_ip.sort_values('Veces_bloqueada', ascending=False).head(10)

    fig, ax = plt.subplots(figsize=(12, 5))
    sns.barplot(data=top10_ips, x='Veces_bloqueada', y='IP', palette='Reds_r', ax=ax)
    ax.set_title('Top 10 IPs más bloqueadas', fontsize=14, pad=15)
    ax.set_xlabel('Nº de veces bloqueada')
    ax.set_ylabel('IP')
    ax.grid(axis='x', linestyle='--', alpha=0.5)
    sns.despine()
    plt.tight_layout()
    plt.savefig('img/top10_ips.png', dpi=150, bbox_inches='tight')
    plt.show()