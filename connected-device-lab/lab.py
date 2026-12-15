from datetime import datetime
from pathlib import Path
from time import monotonic, sleep

DEVICES = ("loader-01", "excavator-02")
TIMEOUT = 7  # seconds without a check-in
log_path = Path(__file__).with_name("lab.log")
last_seen = {}
offline = set()

with log_path.open("a", encoding="utf-8") as log:
    def record(message):
        line = f"{datetime.now().isoformat(timespec='seconds')}  {message}"
        print(line)
        log.write(line + "\n")
        log.flush()

    record("START: simulated devices")
    for tick in range(12):
        now = monotonic()

        # Simulate the excavator losing its connection for five ticks.
        for device in DEVICES:
            if device == "excavator-02" and 3 <= tick < 8:
                continue
            last_seen[device] = now
            record(f"CHECK-IN: {device}")

        for device, seen_at in last_seen.items():
            if now - seen_at >= TIMEOUT and device not in offline:
                offline.add(device)
                record(f"ALERT: {device} stopped reporting")
            elif device in offline and now - seen_at < TIMEOUT:
                offline.remove(device)
                record(f"RECOVERED: {device} is reporting again")

        sleep(1)
    record("END")