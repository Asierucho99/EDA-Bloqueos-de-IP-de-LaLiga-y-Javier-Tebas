def limpiar_proveedores(df):
    """
    Normaliza la columna Proveedor unificando valores
    que representan lo mismo pero están escritos diferente.
    """
    df['Proveedor'] = df['Proveedor'].replace({
        'Cloudflare (R2)':    'Cloudflare',
        'Cloudflare R2':      'Cloudflare',
        'Cloudflare (CDNJS)': 'Cloudflare',
        'AWS (Cloudfront)':   'AWS Cloudfront',
        'AWS S3 us-east-1':   'AWS S3',
        'AWS S3 us-east-2':   'AWS S3',
        'AWS S3 eu-central-1':'AWS S3',
        'AWS S3 eu-north-1':  'AWS S3',
        'AWS S3 eu-west-1':   'AWS S3',
        'AWS S3 eu-west-3':   'AWS S3'
    })

    df = df[df['Proveedor'] != 'Batch add from Domain Checker (1/4/2026)']

    return df