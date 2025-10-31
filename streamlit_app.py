import json, time, threading, queue
import pandas as pd
import streamlit as st
from confluent_kafka import Consumer

BOOTSTRAP = "localhost:19092"
TOPIC = "demo.events.v1"

q = queue.Queue(maxsize=10000)
counts = {"view": 0, "click": 0, "purchase": 0}
hist = []

def worker():
    c = Consumer({
        "bootstrap.servers": BOOTSTRAP,
        "group.id": "st-consumer",
        "auto.offset.reset": "latest",
        "enable.auto.commit": True
    })
    c.subscribe([TOPIC])
    try:
        while True:
            msg = c.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                continue
            v = msg.value()
            q.put(v)
    finally:
        c.close()

t = threading.Thread(target=worker, daemon=True)
t.start()

st.set_page_config(layout="wide")
st.title("Kafka ao vivo • demo.events.v1")

placeholder_chart = st.empty()
placeholder_kpis = st.empty()
placeholder_table = st.empty()

last_flush = time.time()

while True:
    try:
        v = q.get(timeout=1)
        evt = json.loads(v.decode())
        et = evt.get("event_type", "view")
        counts[et] = counts.get(et, 0) + 1
        hist.append(evt)
    except:
        pass

    now = time.time()
    if now - last_flush >= 1:
        import pandas as pd
        df = pd.DataFrame(hist[-500:])
        if not df.empty:
            with placeholder_kpis.container():
                c1, c2, c3 = st.columns(3)
                c1.metric("views", counts.get("view", 0))
                c2.metric("clicks", counts.get("click", 0))
                c3.metric("purchases", counts.get("purchase", 0))

            kpi_df = pd.DataFrame([counts]).T.reset_index()
            kpi_df.columns = ["event_type", "count"]
            chart_df = kpi_df.set_index("event_type")
            with placeholder_chart.container():
                st.bar_chart(chart_df)

            with placeholder_table.container():
                st.dataframe(df.tail(20))

        last_flush = now
