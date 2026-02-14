from dotenv import load_dotenv

load_dotenv()  # Load OPENAI_API_KEY from .env

from orchestrator import run_agents

# Simulated alert trigger (like Grafana webhook)
payload = {
    "alert_name": "High Packet Drop",
    "instance": "node1"
}

result = run_agents(payload)

print("===== AI Analysis =====")
print(result)
