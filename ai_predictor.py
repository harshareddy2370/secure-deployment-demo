# ai_predictor.py
import random
import json
from datetime import datetime
LOGFILE = "logs/ai_prediction.log"

def predict_vulnerability(logs_text):
    # Toy random predictor for demo
    score = random.random()
    if score > 0.75:
        risk = "High"
    elif score > 0.4:
        risk = "Medium"
    else:
        risk = "Low"
    return {"timestamp": datetime.utcnow().isoformat() + "Z",
            "input": logs_text,
            "risk": risk,
            "score": round(score, 2)}

def append_log(entry):
    import os
    os.makedirs("logs", exist_ok=True)
    with open(LOGFILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")

if __name__ == "__main__":
    sample = "Sample build logs: warnings but no failures"
    r = predict_vulnerability(sample)
    append_log(r)
    print("AI Predictor result:", r["risk"], "(score:", r["score"], ")")
    print("Log appended to", LOGFILE)
