import json
import pandas as pd

def cargar_datos(ruta):
    """
    Carga el archivo JSON de hayahora.futbol 
    y lo convierte en un DataFrame aplanado.
    """
    with open(ruta, 'r') as f:
        raw = json.load(f)
    
    rows = []
    for entry in raw['data']:
        for change in entry['stateChanges']:
            rows.append({
                'IP':          entry['ip'],
                'Operador':    entry['isp'],
                'Proveedor':   entry['description'],
                'Fecha_hora':  change['timestamp'],
                'Bloqueado':   change['state']
            })
    
    df = pd.DataFrame(rows)
    df['Fecha_hora'] = pd.to_datetime(df['Fecha_hora'], utc=True).dt.tz_convert('Europe/Madrid')
    
    return df