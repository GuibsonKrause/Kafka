Demo Kafka local com Python + Streamlit (Redpanda + Console UI)
==================================================================

Este guia mostra como rodar TUDO do zero após clonar/baixar o projeto:

- Sobe Kafka compatível (Redpanda) + Console UI web (Docker)
- Cria o tópico `demo.events.v1`
- Prepara venv Python e instala dependências
- Roda o Producer (gera eventos)
- Roda o Dashboard (Streamlit) com gráfico/KPIs ao vivo
- (Opcional) Roda um consumidor de terminal (logs “crus”)
- Troubleshooting e como parar tudo

------------------------------------------------------------------
REQUISITOS
------------------------------------------------------------------
- Git
- Docker + Docker Compose
- Python 3.9+ (recomendado 3.10/3.11)
- Navegador (UI do Console e Streamlit)

------------------------------------------------------------------
1) CLONAR O REPOSITÓRIO
------------------------------------------------------------------
Com Git:
```
git clone <URL_DO_REPO>
cd <PASTA_DO_REPO>
```

Se baixou um .zip, apenas extraia e:
```
cd kafka_python_streamlit_demo
```

Arquivos principais esperados:
```
docker-compose.yml
producer.py
streamlit_app.py
consumer.py
README.md  (opcional, versão markdown)
```

------------------------------------------------------------------
2) SUBIR KAFKA (REDPANDA) + CONSOLE UI
------------------------------------------------------------------
```
docker compose up -d
docker compose ps
```

Abra a UI do Console:
```
http://localhost:8080
```

------------------------------------------------------------------
3) CRIAR O TÓPICO `demo.events.v1`
------------------------------------------------------------------
OPÇÃO A — pela UI (mais simples)
1. Acesse http://localhost:8080
2. Topics → Create topic
3. Name: demo.events.v1
   Partitions: 3
   Replication factor: 1
4. Create

OPÇÃO B — via `rpk` dentro do container
```
docker compose exec redpanda rpk topic create demo.events.v1 -p 3 -r 1
docker compose exec redpanda rpk topic list
docker compose exec redpanda rpk topic describe demo.events.v1
```

------------------------------------------------------------------
4) PREPARAR A VENV PYTHON E INSTALAR DEPENDÊNCIAS
------------------------------------------------------------------
Linux/macOS
```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install streamlit confluent-kafka pandas
```

Windows (PowerShell)
```
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install streamlit confluent-kafka pandas
```

Dica: se `confluent-kafka` falhar para compilar, verifique ferramentas de build.
Em SOs recentes costuma haver wheel pronto (sem compilar).

------------------------------------------------------------------
5) PRODUCER (GERA EVENTOS)
------------------------------------------------------------------
Em um terminal (venv ativada):
```
python producer.py
```

Saída esperada (exemplo):
```
ok -> demo.events.v1 part 0 offset 123
```

Na UI (http://localhost:8080) o tópico crescerá.

------------------------------------------------------------------
6) DASHBOARD (STREAMLIT) — VISUAL AO VIVO
------------------------------------------------------------------
Abra outro terminal (mesma venv):
```
python -m streamlit run streamlit_app.py
```

O Streamlit abrirá um link (ex.: http://localhost:8501).
Deixe o `producer.py` rodando para gráficos/KPIs em tempo real.

Porta ocupada? Use outra:
```
python -m streamlit run streamlit_app.py --server.port 8502
```

Se aparecer “command not found” para streamlit, rode **sempre** via:
```
python -m streamlit run streamlit_app.py
```

------------------------------------------------------------------
7) (OPCIONAL) CONSUMIDOR DE TERMINAL (LOGS “CRUS”)
------------------------------------------------------------------
```
python consumer.py
```

Imprime os eventos JSON recebidos.

------------------------------------------------------------------
8) TROUBLESHOOTING (PROBLEMAS COMUNS)
------------------------------------------------------------------
UI não abre / conexão recusada
```
docker compose ps
docker compose logs -f
```
- Verifique portas: 8080 (UI), 19092 (broker externo), 9644 (admin).

Producer sem conectar no broker
- Confirme bootstrap: localhost:19092 (compose exporta essa porta)
- Tópico existe? Crie ou revise o nome (deve ser demo.events.v1)

Streamlit não inicia
```
pip install streamlit confluent-kafka pandas
python -m streamlit run streamlit_app.py
```

Nada aparece no dashboard
- Producer está rodando?
- UI mostra mensagens chegando?
- Atualize a página do Streamlit e aguarde alguns segundos

Windows (PowerShell) — ativar venv se der erro de execução
```
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

------------------------------------------------------------------
9) PARAR E LIMPAR TUDO
------------------------------------------------------------------
Parar containers e remover volumes (dados do broker):
```
docker compose down -v
```

Sair da venv (Linux/macOS/Windows):
```
deactivate
```

------------------------------------------------------------------
NOTAS FINAIS
------------------------------------------------------------------
- Este demo usa Redpanda (compatível com Kafka) por ser leve e simples.
- Produção real costuma usar múltiplos brokers, RF > 1, autenticação e observabilidade.
- O Producer envia JSON com: event_id, user_id, event_type, amount, event_time.
- O Dashboard (Streamlit) consome em tempo real e exibe o "pulso" do sistema.
