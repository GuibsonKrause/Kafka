from confluent_kafka import Consumer
import json

BOOTSTRAP = "localhost:19092"
TOPIC = "demo.events.v1"

c = Consumer({
    "bootstrap.servers": BOOTSTRAP,
    "group.id": "cli-consumer",
    "auto.offset.reset": "earliest"
})
c.subscribe([TOPIC])

print("Consumindo de", TOPIC, "em", BOOTSTRAP)
try:
    while True:
        msg = c.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            continue
        v = msg.value()
        print(json.loads(v.decode()))
finally:
    c.close()
