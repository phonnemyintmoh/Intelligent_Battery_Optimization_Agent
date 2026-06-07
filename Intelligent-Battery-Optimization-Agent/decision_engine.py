def generate_recommendations(battery, usage, high_usage_processes, risks):
    """
    Rule-based agentic decision engine.

    The system observes data, analyzes risk, decides what condition exists,
    and recommends safe actions to the user.
    """
    recommendations = []

    battery_percent = battery["percent"]
    charging = battery["charging"]
    cpu = usage["cpu_percent"]
    memory = usage["memory_percent"]

    if battery_percent != "N/A":
        if battery_percent <= 20 and charging is False:
            recommendations.append("Battery is critically low. Connect the charger immediately.")
        elif battery_percent <= 30 and charging is False:
            recommendations.append("Battery is low. Reduce workload or connect charger soon.")

    if charging is True:
        recommendations.append("Laptop is charging. Battery risk is lower.")

    if cpu >= 60:
        recommendations.append("CPU usage is high. Close unnecessary heavy applications.")

    if memory >= 75:
        recommendations.append("RAM usage is high. Close unused browser tabs or applications.")

    if high_usage_processes:
        top_process = high_usage_processes[0]
        recommendations.append(
            f"High resource process detected: {top_process['name']} "
            f"(CPU: {top_process['cpu_percent']}%, RAM: {top_process['memory_percent']}%)."
        )
        recommendations.append("Check this process and close it if it is not important.")

    if not risks and not high_usage_processes:
        recommendations.append("System condition is normal. No immediate action is needed.")

    recommendations.append("Use battery saver mode and reduce screen brightness to extend battery life.")

    return recommendations


def decide_status(risks):
    """
    Gives a simple final condition for the dashboard.
    """
    if "Critical battery level" in risks:
        return "CRITICAL"
    if risks:
        return "WARNING"
    return "NORMAL"
