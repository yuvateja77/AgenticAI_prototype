# Agent 1: Collect logs from local files
def collect_logs(instance):
    """
    instance: node1 or node2
    returns log text
    """
    try:
        with open(f"logs/{instance}.log", "r") as f:
            logs = f.read()
        return logs
    except FileNotFoundError:
        return f"[ERROR] Log file for {instance} not found."
