import gathering

df = gathering.currency

# Flattening multiindex
df.columns = [f'{h1}_{h2}' for h1, h2 in df.columns]

# Resetting index to turn date into a column
df = df.reset_index()

df.columns = [c.lower() for c in df.columns]

df = df.rename(columns={
    'close_btc-usd': 'btc_close',
    'close_trx-usd': 'trx_close',
    'volume_btc-usd': 'btc_volume',
    'volume_trx-usd': 'trx_volume'
    })

df['formatted_date'] = df['date'].dt.strftime('%d/%m/%Y')

print(df)