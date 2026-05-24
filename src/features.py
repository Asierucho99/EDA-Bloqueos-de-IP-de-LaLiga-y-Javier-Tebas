def crear_features_fecha(df):
    """
    Crea nuevas columnas a partir de la columna Fecha_hora:
    - Hora: hora del día
    - Dia_semana: día de la semana en español
    - Mes: mes del año
    """
    df['Hora'] = df['Fecha_hora'].dt.hour
    df['Mes'] = df['Fecha_hora'].dt.month
    df['Dia_semana'] = df['Fecha_hora'].dt.day_name(locale='es_ES')
    
    return df