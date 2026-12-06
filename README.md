# AI-SOC-triage (DI6005 – Ethical Hacking Project)

Utvärdering av lokal LLM-baserad larmtriage (`llama3.2:1b` via Ollama) jämfört med statiska Detection & Response-regler i LimaCharlie Cloud EDR vid PowerShell-baserade angrepp, falsklarm och prompt injection.

Projektet bygger vidare på labbmiljön i [`cloud-soc-detection-lab`](https://github.com/helenasamavat/cloud-soc-detection-lab). Den fullständiga projektrapporten finns i [`docs/writeup.md`](docs/writeup.md).

## Projektstruktur

```text
AI-SOC-triage/
├── data/
│   ├── telemetry_sample.json   # 11 NEW_PROCESS-händelser (8 syntetiska + 3 verkliga LC-detektioner)
│   └── facit.md                # Rättningsmall med förväntad klassificering och MITRE-mappning
├── docs/
│   └── writeup.md              # Fullständig projektrapport
├── prompts/
│   ├── prompt_v1.txt           # Baslinjeprompt (v1)
│   └── prompt_v2.txt           # Optimerad systemprompt (v2)
├── results/
│   ├── resultat_v1.txt         # Sparad utdata från baslinjekörning (llama3.2:1b, temp 0.0)
│   └── resultat_v2.txt         # Sparad utdata efter promptoptimering
├── rules/
│   ├── rule.yaml               # Ursprunglig LimaCharlie D&R-regel
│   └── rule_v2.yaml            # Förbättrad D&R-regel (v2)
└── scripts/
    ├── ai_triage.py            # Kör lokal larmtriage via Ollama mot telemetry_sample.json
    └── fetch_lc.py             # Hämtar historiska detektioner från LimaCharlie Insight REST API
```
## Kom igång lokalt

### Testad miljö & förkrav
Projektet är utvecklat och verifierat i följande miljö:
* **Python:** 3.14 (fungerar med Python 3.10+)
* **Ollama:** vX.X.X *(fyll i från `ollama --version`)*
* **Språkmodell:** `llama3.2:1b` (`temperature: 0.0`)

### Installation och körning

1. **Klona repot och gå in i projektmappen:**
   ```bash
   git clone [https://github.com/helenasamavat/AI-SOC-triage.git](https://github.com/helenasamavat/AI-SOC-triage.git)
   cd AI-SOC-triage
   ```

2. **Ladda ner språkmodellen i Ollama:**
   ```bash
   ollama pull llama3.2:1b
   ```

3. **Installera beroenden:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Kör AI-triage mot datasetet (11 events):**
   * Baslinjekörning (v1):
     ```bash
     python scripts/ai_triage.py prompts/prompt_v1.txt results/resultat_v1.txt
     ```
   * Optimerad körning (v2):
     ```bash
     python scripts/ai_triage.py prompts/prompt_v2.txt results/resultat_v2.txt
     ```

## Projektgrupp
* **Helena Samavat** – [GitHub](https://github.com/helenasamavat) | [LinkedIn](https://www.linkedin.com/in/helena-samavat-0aaa12236/)
* **Mariam Othman** – [GitHub/LinkedIn-länk]
* **Marielle Talavera La Rosa** – [GitHub/LinkedIn-länk]