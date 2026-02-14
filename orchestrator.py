from agents.collector import collect_logs
from agents.analyzer import analyze_logs

def run_agents(payload):
    """
    Orchestrates multiple agents
    payload: dictionary with keys 'alert_name' and 'instance'
    """
    print(f"Trigger received: {payload['alert_name']} for {payload['instance']}")
    
    # Agent 1: Collect logs
    logs = collect_logs(payload["instance"])
    print(f"Logs collected:\n{logs}\n")

    # Agent 2: Analyze logs
    analysis = analyze_logs(logs)
    return analysis
