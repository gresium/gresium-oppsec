# Supply-Chain / ML Model Backdoor Triage

**Platform:** TryHackMe · **Topic:** malicious ML model + beacon-log flag assembly

## Scenario
Flag split across two artefacts: a beacon log and a malicious Keras `.h5` model.

## Steps
```bash
find /opt/supply-chain -name "inspect_h5_model.py"
# correct model:
#   /opt/supply-chain/incident/models/candidate_model.h5
python3 /opt/supply-chain/tools/inspect_h5_model.py   # extracts the exfil suffix
```
- Beacon log gave the flag prefix; the `.h5` inspection gave the suffix.
- Don't grab adjacent fields by mistake — a `SESSION BLOCKED` reason field looked
  like flag text but wasn't.
- Watch for leetspeak: `ln` in the log was actually `1n`.
- A separate task: query the candidate AI agent in the chat UI directly to get a
  policy-template flag (not in the terminal logs).

## Takeaway
Treat model files as code — inspect layers/custom objects before loading; a Lambda
layer or custom object is a classic backdoor vector.

---

<div align="center">

**Author | Gresa Hisa**

</div>
