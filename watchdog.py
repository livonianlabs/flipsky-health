"""The watchdog of FlipSky's health checker: heartbeat.json older than 50 min fails the run, and GitHub e-mails the
failure (no keys here; a dead VM can't send its own Telegram note)."""
import json, sys, time
hb = json.load(open("heartbeat.json"))
age = (time.time() - hb["t"]) / 60
print(f"heartbeat {age:.0f} min old, {hb.get('ok')}/{hb.get('checks')} checks passed")
if age > 50:
    print("::error::FlipSky health checks stopped: the Oracle VM or its cron is down")
    sys.exit(1)
