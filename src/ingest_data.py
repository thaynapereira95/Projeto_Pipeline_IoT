import pandas as pd
from sqlalchemy import create_engine

print("Iniciando ingestão.")

engine = create_engine("postgresql://iot:123456@localhost:5432/iotdb")

df = pd.read_csv("data/temperature.csv")

df = df.rename(columns={
    "noted_date": "timestamp",
    "temp": "temperature",
    "room_id/id": "device_id"
})

df['timestamp'] = pd.to_datetime(df['timestamp'], dayfirst=True)

df.to_sql("temperature_readings", engine, if_exists="replace", index=False)

print("Dados inseridos com sucesso!")