import csv
import json
from pathlib import Path


path = Path("data/3890300.json")
with path.open("r", encoding = "utf-8") as f:
    data = json.load(f)

shots = [e for e in data if e.get("type", {}).get("name") == "Shot"]
print("Shot count:", len(shots))

shot_keys = set()

for e in shots:
    shot = e.get("shot") or {}
    shot_keys.update(shot.keys())
    
print("Keys inside event['shot']: ", sorted(shot_keys))

rows = []
for e in data:
    if (e.get("type") or {}).get("name") != "Shot":
        continue
    
    shot = e.get("shot") or {}
    loc = e.get("location") or []
    end_loc = shot.get("end_location") or []
    outcome_name = (shot.get("outcome") or {}).get("name")

    row = {
        "event_id": e.get("id"),
        "period": e.get("period"),
        "minute": e.get("minute"),
        "second": e.get("second"),
        "team": (e.get("team") or {}).get("name"),
        "player": (e.get("player") or {}).get("name"),
        "x": loc[0] if len(loc) > 0 else None,
        "y": loc[1] if len(loc) > 1 else None,
        "end_x": end_loc[0] if len(end_loc) > 0 else None,
        "end_y": end_loc[1] if len(end_loc) > 1 else None,
        "xg": shot.get("statsbomb_xg"),
        "outcome": outcome_name,
        "is_goal": outcome_name == "Goal",
        "body_part": (shot.get("body_part") or {}).get("name"),
        "technique": (shot.get("technique") or {}).get("name"),
        "shot_type": (shot.get("type") or {}).get("name"),
        "first_time": bool(shot.get("first_time", False)),
    }
    rows.append(row)

with open("shots.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved {len(rows)} rows to shots.csv")
