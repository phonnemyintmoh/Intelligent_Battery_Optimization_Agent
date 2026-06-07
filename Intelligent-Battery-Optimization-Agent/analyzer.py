def analyze_processes(processes, cpu_threshold=10, memory_threshold=5):
    """
    Finds processes that may drain battery.

    A process is considered risky if:
    - CPU usage is higher than cpu_threshold
    - OR memory usage is higher than memory_threshold
    """
    high_usage_processes = []

    for process in processes:
        if (
            process["cpu_percent"] >= cpu_threshold
            or process["memory_percent"] >= memory_threshold
        ):
            high_usage_processes.append(process)

    return high_usage_processes


def analyze_battery_risk(battery, usage):
    """
    Checks whether the laptop is in a risky battery condition.
    """
    risks = []

    battery_percent = battery["percent"]
    charging = battery["charging"]
    cpu = usage["cpu_percent"]
    memory = usage["memory_percent"]

    if battery_percent != "N/A":
        if battery_percent <= 20 and charging is False:
            risks.append("Critical battery level")
        elif battery_percent <= 30 and charging is False:
            risks.append("Low battery level")

    if cpu >= 60:
        risks.append("High CPU usage")

    if memory >= 75:
        risks.append("High RAM usage")

    return risks
