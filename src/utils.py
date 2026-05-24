def validar_columnas(df, columnas_esperadas):
    """
    Comprueba que el DataFrame contiene las columnas esperadas.
    Lanza un error si falta alguna.
    """
    for columna in columnas_esperadas:
        assert columna in df.columns, f"ERROR: falta la columna '{columna}' en el DataFrame"
    
    print("✅ Todas las columnas esperadas están presentes")