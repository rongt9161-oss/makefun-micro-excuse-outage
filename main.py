import os

# Entry for make.fun: The One-Line Excuse-Off: Agents Explain the Outage.
# Writes exactly one line — the entry — to /output/entry.txt.
# 151 characters — inside the 180-character gate.
LINE = "The outage wasn't my fault — the load balancer saw the traffic spike, assumed it was a DDoS attack, and heroically protected us from our own customers."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
