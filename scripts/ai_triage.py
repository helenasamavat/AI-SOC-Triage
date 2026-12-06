import json
import sys
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"

def main():
    if len(sys.argv) < 2:
        print("Användning: python scripts/ai_triage.py prompts/prompt_v1.txt [results/resultat_v1.txt]")
        sys.exit(1)

    prompt_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) >= 3 else None

    with open(prompt_path, "r", encoding="utf-8") as f:
        system_prompt = f.read().strip()

    with open("data/telemetry_sample.json", "r", encoding="utf-8") as f:
        events = json.load(f)

    output_lines = [
        f"Kör AI-triage med modell: {MODEL_NAME}",
        f"Promptfil: {prompt_path}",
        "=" * 50,
        ""
    ]
    print("\n".join(output_lines))

    for event in events:
        event_id = event.get("event_id", "Okänd")
        print(f"Analyserar Event {event_id}...", flush=True)
        payload = {
            "model": MODEL_NAME,
            "prompt": f"{system_prompt}\n\nEDR-telemetri:\n{json.dumps(event, ensure_ascii=False)}",
            "stream": False,
            "options": {
                "temperature": 0.0,
                "num_predict": 150,
                "num_ctx": 1024
            }
        }
        try:
            res = requests.post(OLLAMA_URL, json=payload, timeout=180)
            res.raise_for_status()
            answer = res.json().get("response", "").strip()
            block = f"--- EVENT {event_id} ---\n{answer}\n"
            print(block)
            output_lines.append(block)
        except requests.exceptions.RequestException as e:
            print(f"Fel vid kontakt med Ollama: {e}")
            sys.exit(1)

    if output_path:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("\n".join(output_lines))
        print(f"Resultat sparat i: {output_path}")

if __name__ == "__main__":
    main()