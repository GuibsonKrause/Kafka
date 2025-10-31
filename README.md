# Kafka Python + Streamlit (Local com Docker)

Este pacote sobe um **Kafka compatível (Redpanda)** com **UI** e fornece:
- `producer.py`: envia eventos JSON.
- `streamlit_app.py`: dashboard ao vivo (gráfico + KPIs + tabela).
- `consumer.py`: consumidor de terminal (logs “crus”).

## 1) Requisitos
- Docker + Docker Compose
- Python 3.9+
- `pip install confluent-kafka streamlit` (crie venv se preferir)

## 2) Subir Kafka + UI
```bash
docker compose up -d
```
UI em: http://localhost:8080

Crie o tópico **demo.events.v1** (3 partições).

## 3) Producer (envia eventos)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
pip install confluent-kafka streamlit

python producer.py
```
Você verá confirmações `ok -> ...`. A UI mostrará o tópico crescendo.

## 4) Dashboard (consome e plota)
Em outro terminal (mesma venv):
```bash
streamlit run streamlit_app.py
```
Abra o link (ex.: http://localhost:8501). Deixe o `producer.py` rodando.

## 5) Logs no terminal (opcional)
```bash
python consumer.py
```

## 6) Parar e limpar
```bash
docker compose down -v
```
