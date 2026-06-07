import tkinter as tk
from dashboard import BatteryOptimizationDashboard


def main():
    root = tk.Tk()
    app = BatteryOptimizationDashboard(root)
    root.mainloop()


if __name__ == "__main__":
    main()
