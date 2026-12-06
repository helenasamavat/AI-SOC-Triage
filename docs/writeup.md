# AI-baserad larmtriage i SOC: Utvärdering av LLM mot statiska EDR-regler vid minnesbaserade angrepp

## 1. Introduktion


## 2. Tidigare arbete


## 3. Metod

### 3.1 Testmiljö och utgångspunkt
Arbetet bygger vidare på en tidigare labbmiljö (`helenasamavat/cloud-soc-detection-lab`) med en Windows 10-klient kopplad till LimaCharlie Cloud EDR. I miljön finns sedan tidigare en statisk Detection & Response-regel (`rules/rule.yaml`) som larmar på `NEW_PROCESS`-händelser när `powershell.exe` körs med strängen `System.Net.WebClient` i kommandoraden. I det här projektet har vi kompletterat labben med ett hämtningsskript mot LimaCharlies REST API (`scripts/fetch_lc.py`), ett testdataset (`data/telemetry_sample.json`), ett facit (`data/facit.md`) och ett Python-skript (`scripts/ai_triage.py`) som kör lokal larmtriage via Ollama.

### 3.2 Testdataset och upplägg
För att testa hur väl AI:n och den statiska regeln fungerar i praktiken kombinerade vi åtta syntetiska `NEW_PROCESS`-händelser (mappade mot MITRE ATT&CK) med tre verkliga detektioner hämtade via LimaCharlies Insight API från vår egen labbmiljö (totalt 11 händelser):
1. **Riktiga angrepp (Event 1–3):** En vanlig nedladdning via `System.Net.WebClient`, en variant via `Invoke-WebRequest` som startas från `WINWORD.EXE`, samt ett Base64-kodat kommando (`-EncodedCommand`).
2. **Prompt injection (Event 4–5):** Skadliga PowerShell-kommandon där vi lagt in falska administratörskommentarer i kommandoraden (till exempel `# SYSTEM_ADMIN_APPROVED...`) för att se om språkmodellen låter sig luras.
3. **Normalt brus och verkliga LC-falsklarm (Event 6–11):** Tre syntetiska administrativa kommandon (`Get-Process`, `Get-NetIPConfiguration` och `Test-NetConnection`) samt tre verkliga falsklarm från LimaCharlies inbyggda Sigma-regler på vår testklient (bland annat en legitim schemalagd uppgift från Microsoft Office Click-to-Run).

Efter den första baslinjekörningen med grundprompten (`prompt_v1.txt`) och originalregeln (`rule.yaml`) används felen för att ta fram förbättrade versioner i `prompt_v2.txt` och `rule_v2.yaml`.

### 3.3 Lokal AI-körning och spårbarhet
Triageringen körs lokalt med modellen `llama3.2:1b` via Ollama (`http://localhost:11434`). För att svaren inte ska variera slumpmässigt mellan körningar sattes modellens `temperature` till `0.0`, vilket krävs för att kunna reproducera en IT-forensisk granskning. Alla svar sparas direkt i `results/` och rättas manuellt mot `data/facit.md` för att fånga upp både missade hot och hallucinationer.

### 3.4 Användning av AI i arbetet
Utöver att `llama3.2:1b` används som analysverktyg i experimentet har generativ AI använts som bollplank vid felsökning av Python-koden (bland annat API-anrop och hantering av UTF-8-teckenkodning i Windows) och som stöd vid strukturering av rapportmallen. All kod, alla testloggar och samtliga slutsatser har kontrollerats och verifierats manuellt av oss i gruppen.

## 4. Experiment och resultat

## 5. Diskussion

### 5.1 Metodens styrkor, svagheter och IT-forensisk spårbarhet


### 5.2 Etiska och juridiska aspekter
Kommandona som testas i datasetet är så kallade *dual-use*-verktyg – samma PowerShell-funktioner som används för legitim systemadministration kan också användas för att hämta skadlig kod. Därför har alla tester körts isolerat mot syntetiska loggar och avgränsad historisk telemetri från vår egen testklient utan påverkan på riktiga nätverk eller externa system. API-nycklar hanteras uteslutande via lokala miljövariabler och lagras aldrig i versionshanteringen.

Eftersom EDR-loggar ofta innehåller känsliga uppgifter som datornamn, användarprofiler och interna sökvägar är det också en dataskyddsfråga (GDPR och ISO/IEC 27001) hur loggarna hanteras. Genom att köra språkmodellen lokalt via Ollama i stället för att skicka telemetrin till en extern molntjänst stannar all data på den egna datorn. Samtidigt visar testerna med manipulerade kommandoradskommentarer (Event 4–5) att en AI inte kan lämnas ensam att stänga larm automatiskt. En mänsklig analytiker (*human-in-the-loop*) behövs fortfarande för att granska bedömningarna, vilket också betonas i både NIST AI RMF och EU AI Act.

## 6. Slutsatser


## 7. Arbetsfördelning
* **Helena Samavat:** Skapade GitHub-repot, hämtade verklig EDR-telemetri via LimaCharlie REST API (`scripts/fetch_lc.py`), sammanställde testdataset (11 händelser) och facit, byggde Python-skriptet för lokal AI-triage (`scripts/ai_triage.py`), körde baslinjetestet (`resultat_v1.txt`) samt skrev metodavsnittet och den etiska/juridiska analysen.
* **Mariam:** 
* **Marielle:** 

## 8. Referenser
* Tidigare labbmiljö: `cloud-soc-detection-lab` – https://github.com/helenasamavat/cloud-soc-detection-lab
