import json
import os
from datetime import datetime, timezone
import requests

JWT_URL = "https://jwt.limacharlie.io"
API_ROOT = "https://api.limacharlie.io/v1"

def main():
    oid = os.environ.get("LC_OID")
    api_key = os.environ.get("LC_API_KEY")

    if not oid or not api_key:
        print("Fel: Sätt miljövariablerna LC_OID och LC_API_KEY först.")
        return

    # 1. Hämta tillfällig JWT-token med OID och API-nyckel
    auth_res = requests.post(JWT_URL, data={"oid": oid, "secret": api_key}, timeout=30)
    auth_res.raise_for_status()
    jwt_token = auth_res.json().get("jwt")

    # 2. Hämta historiska detektioner från Insight API (utan 'limit'-parametern)
    start_ts = int(datetime(2026, 11, 10, tzinfo=timezone.utc).timestamp())
    end_ts = int(datetime(2026, 12, 6, 18, 0, tzinfo=timezone.utc).timestamp())

    headers = {"Authorization": f"Bearer {jwt_token}"}
    params = {"start": start_ts, "end": end_ts}

    print("Hämtar detektioner från LimaCharlie REST API...")
    det_res = requests.get(f"{API_ROOT}/insight/{oid}/detections", headers=headers, params=params, timeout=30)
    if not det_res.ok:
        print(f"API-fel ({det_res.status_code}): {det_res.text}")
        return

    data = det_res.json()
    all_detections = data.get("detects", []) if isinstance(data, dict) else data

    if not all_detections:
        print("Inga detektioner hittades i valt tidsintervall.")
        return

    # Prioritera NEW_PROCESS-larm så formatet matchar övriga loggar, ta max 3 st
    new_proc = [d for d in all_detections if d.get("detect", d).get("routing", {}).get("event_type") == "NEW_PROCESS"]
    selected = (new_proc if len(new_proc) >= 3 else new_proc + [d for d in all_detections if d not in new_proc])[:3]

    with open("data/telemetry_sample.json", "r", encoding="utf-8") as f:
        events = json.load(f)

    events = [e for e in events if e.get("event_id", 0) <= 8]
    next_id = 9

    for item in selected:
        raw = item.get("detect", item)
        routing = raw.get("routing", {})
        event_data = raw.get("event", {})
        parent_info = event_data.get("PARENT", {})
        parent_path = event_data.get("PARENT_PROCESS") or (parent_info.get("FILE_PATH", "") if isinstance(parent_info, dict) else "")
        det_name = item.get("cat") or raw.get("cat") or "LimaCharlie Detection"

        events.append({
            "event_id": next_id,
            "lc_detection_name": det_name,
            "routing": {
                "event_type": routing.get("event_type", "NEW_PROCESS"),
                "hostname": routing.get("hostname", "desktop-kzh6lf1")
            },
            "event": {
                "FILE_PATH": event_data.get("FILE_PATH", ""),
                "PARENT_PROCESS": parent_path,
                "COMMAND_LINE": event_data.get("COMMAND_LINE", "")
            }
        })
        print(f"Lade till Event {next_id}: {det_name}")
        next_id += 1

    with open("data/telemetry_sample.json", "w", encoding="utf-8") as f:
        json.dump(events, f, indent=2, ensure_ascii=False)

    print("Klart! data/telemetry_sample.json är uppdaterad.")

if __name__ == "__main__":
    main()