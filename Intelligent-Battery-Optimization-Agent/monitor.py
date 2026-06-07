import psutil
import time


def get_battery_status():
    """
    Reads laptop battery information using psutil.
    Returns battery percentage, charging status, and remaining time.
    """
    battery = psutil.sensors_battery()

    if battery is None:
        return {
            "percent": "N/A",
            "charging": "N/A",
            "secs_left": "N/A"
        }

    return {
        "percent": battery.percent,
        "charging": battery.power_plugged,
        "secs_left": battery.secsleft
    }


def get_system_usage():
    """
    Reads CPU and RAM usage.
    cpu_percent shows how much CPU is being used.
    memory_percent shows how much RAM is being used.
    """
    return {
        "cpu_percent": psutil.cpu_percent(interval=1),
        "memory_percent": psutil.virtual_memory().percent
    }


def get_running_processes(limit=10):
    """
    Reads currently running processes and returns the top processes
    based on CPU and memory usage.
    """
    processes = []

    for process in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
        try:
            info = process.info
            processes.append({
                "pid": info["pid"],
                "name": info["name"] or "Unknown",
                "cpu_percent": info["cpu_percent"] or 0,
                "memory_percent": round(info["memory_percent"] or 0, 2)
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    processes.sort(
        key=lambda p: (p["cpu_percent"], p["memory_percent"]),
        reverse=True
    )

    return processes[:limit]


def collect_all_data():
    """
    Main monitoring function.
    This combines battery, CPU, RAM, and process information.
    """
    battery = get_battery_status()
    usage = get_system_usage()
    processes = get_running_processes()

    return {
        "battery": battery,
        "usage": usage,
        "processes": processes,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }
