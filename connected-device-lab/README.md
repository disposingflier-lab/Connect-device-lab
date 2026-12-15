This lab simulates two machines checking in once a second. If a machine stops checking in long enough, the monitor raises an alert and logs when it starts reporting again.

On my first run, I used a 3-second timeout. The monitor alerted me that excavator-02 stopped reporting, then logged its recovery. On my second run, I changed the timeout to 7 seconds. The excavator went about 6 seconds between check-ins in both runs, so the shorter timeout caught the outage and the longer one didn’t.

2026-12-15T07:24:47  CHECK-IN: excavator-02
2026-12-15T07:24:50  ALERT: excavator-02 stopped reporting
2026-12-15T07:24:53  RECOVERED: excavator-02 is reporting again

How to run: py lab.py
