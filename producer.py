import json, time, random, uuid
from datetime import datetime
from confluent_kafka import Producer

BOOTSTRAP = "localhost:19092"
TOPIC = "demo.events.v1"

p = Producer({"bootstrap.servers": BOOTSTRAP})

def cb(err, msg):
    if err:
        print("erro:", err)
    else:
        print("ok ->", msg.topic(), "part", msg.partition(), "offset", msg.offset())

print("Enviando eventos para", TOPIC, "em", BOOTSTRAP)
while True:
    evt = {
        "event_id": str(uuid.uuid4()),
        "user_id": f"user_{random.randint(1, 50)}",
        "event_type": random.choice(["view", "click", "purchase"]),
        "amount": round(random.uniform(10, 500), 2),
        "event_time": datetime.utcnow().isoformat(timespec="seconds") + "Z"
    }
    payload = json.dumps(evt).encode()
    key = evt["user_id"].encode()
    p.produce(TOPIC, key=key, value=payload, callback=cb)
    p.poll(0)
    time.sleep(0.1)
