# Pipeline de Dados IoT 

Projeto da disciplina Disruptive Architectures.

## Arquitetura
CSV  Python  PostgreSQL (Docker)  Views SQL  Streamlit

## Tecnologias
- Python
- Docker
- PostgreSQL
- Streamlit
- Plotly

## Execução

### 1. Subir PostgreSQL
docker run --name postgres-iot -e POSTGRES_PASSWORD=123456 -e POSTGRES_USER=iot -e POSTGRES_DB=iotdb -p 5432:5432 -d postgres

### 2. Instalar libs
pip install -r requirements.txt

### 3. Ingestão
python src/ingest_data.py

### 4. Criar views
Executar src/create_views.sql no PostgreSQL

### 5. Rodar dashboard
streamlit run src/dashboard.py

## Insights
- Identificação de sensores com temperaturas elevadas
- Horários com maior volume de leituras
- Variação diária da temperatura