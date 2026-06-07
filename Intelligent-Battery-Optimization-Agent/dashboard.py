import tkinter as tk
from tkinter import ttk, messagebox

from monitor import collect_all_data
from analyzer import analyze_processes, analyze_battery_risk
from decision_engine import generate_recommendations, decide_status


class BatteryOptimizationDashboard:
    """
    Tkinter dashboard for the Intelligent Battery Optimization Agent.
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Intelligent Battery Optimization Agent")
        self.root.geometry("900x650")

        self.title_label = tk.Label(
            root,
            text="Intelligent Battery Optimization Agent",
            font=("Arial", 20, "bold")
        )
        self.title_label.pack(pady=10)

        self.status_frame = tk.LabelFrame(root, text="System Status", font=("Arial", 12, "bold"))
        self.status_frame.pack(fill="x", padx=20, pady=10)

        self.battery_label = tk.Label(self.status_frame, text="Battery: Loading...", font=("Arial", 12))
        self.battery_label.pack(anchor="w", padx=10, pady=3)

        self.cpu_label = tk.Label(self.status_frame, text="CPU Usage: Loading...", font=("Arial", 12))
        self.cpu_label.pack(anchor="w", padx=10, pady=3)

        self.memory_label = tk.Label(self.status_frame, text="RAM Usage: Loading...", font=("Arial", 12))
        self.memory_label.pack(anchor="w", padx=10, pady=3)

        self.agent_status_label = tk.Label(
            self.status_frame,
            text="Agent Status: Loading...",
            font=("Arial", 12, "bold")
        )
        self.agent_status_label.pack(anchor="w", padx=10, pady=3)

        self.process_frame = tk.LabelFrame(root, text="Top Running Processes", font=("Arial", 12, "bold"))
        self.process_frame.pack(fill="both", expand=True, padx=20, pady=10)

        columns = ("PID", "Process Name", "CPU %", "RAM %")
        self.process_table = ttk.Treeview(self.process_frame, columns=columns, show="headings", height=10)

        for col in columns:
            self.process_table.heading(col, text=col)
            self.process_table.column(col, width=180)

        self.process_table.pack(fill="both", expand=True, padx=10, pady=10)

        self.recommendation_frame = tk.LabelFrame(root, text="Agent Recommendations", font=("Arial", 12, "bold"))
        self.recommendation_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.recommendation_box = tk.Text(self.recommendation_frame, height=7, wrap="word", font=("Arial", 11))
        self.recommendation_box.pack(fill="both", expand=True, padx=10, pady=10)

        self.button_frame = tk.Frame(root)
        self.button_frame.pack(pady=10)

        self.refresh_button = tk.Button(
            self.button_frame,
            text="Refresh Now",
            command=self.update_dashboard,
            font=("Arial", 12),
            width=15
        )
        self.refresh_button.pack(side="left", padx=10)

        self.exit_button = tk.Button(
            self.button_frame,
            text="Exit",
            command=root.quit,
            font=("Arial", 12),
            width=15
        )
        self.exit_button.pack(side="left", padx=10)

        self.update_dashboard()

    def update_dashboard(self):
        """
        Refreshes the dashboard with current laptop status.
        """
        try:
            data = collect_all_data()

            battery = data["battery"]
            usage = data["usage"]
            processes = data["processes"]

            high_usage_processes = analyze_processes(processes)
            risks = analyze_battery_risk(battery, usage)
            recommendations = generate_recommendations(battery, usage, high_usage_processes, risks)
            status = decide_status(risks)

            charging_text = "Charging" if battery["charging"] is True else "Not Charging"
            if battery["charging"] == "N/A":
                charging_text = "N/A"

            self.battery_label.config(
                text=f"Battery: {battery['percent']}% | Status: {charging_text}"
            )
            self.cpu_label.config(text=f"CPU Usage: {usage['cpu_percent']}%")
            self.memory_label.config(text=f"RAM Usage: {usage['memory_percent']}%")
            self.agent_status_label.config(text=f"Agent Status: {status}")

            for row in self.process_table.get_children():
                self.process_table.delete(row)

            for process in processes:
                self.process_table.insert(
                    "",
                    "end",
                    values=(
                        process["pid"],
                        process["name"],
                        process["cpu_percent"],
                        process["memory_percent"]
                    )
                )

            self.recommendation_box.delete("1.0", tk.END)

            self.recommendation_box.insert(tk.END, f"Last Updated: {data['timestamp']}\n\n")
            for index, recommendation in enumerate(recommendations, start=1):
                self.recommendation_box.insert(tk.END, f"{index}. {recommendation}\n")

        except Exception as error:
            messagebox.showerror("Error", f"Something went wrong:\n{error}")