import tkinter as tk
from app.utils.constants import REFRESH_INTERVAL_MS


class MainDashboardFrame(tk.Frame):
    def __init__(self, parent, queue_manager):
        super().__init__(parent, padx=16, pady=16)
        self.queue_manager = queue_manager

        header = tk.Label(self, text="Main Dashboard", font=(None, 18, "bold"))
        header.pack(pady=(0, 16))

        self.current_value = tk.Label(self, text="Now Serving: -", font=(None, 16))
        self.current_value.pack(pady=8, fill="x")

        self.waiting_value = tk.Label(self, text="Waiting: 0", font=(None, 14))
        self.waiting_value.pack(pady=8, fill="x")

        self.served_value = tk.Label(self, text="Total Served: 0", font=(None, 14))
        self.served_value.pack(pady=8, fill="x")

        self.status_label = tk.Label(self, text="Status: Ready", anchor="w")
        self.status_label.pack(pady=(12, 0), fill="x")

        self.refresh()

    def refresh(self):
        state = self.queue_manager.get_state()
        current = state.get("current")
        waiting = state.get("waiting", [])
        served_total = state.get("served_total", 0)

        self.current_value.config(text=f"Now Serving: {'T-' + str(current).zfill(3) if current else 'None'}")
        self.waiting_value.config(text=f"Waiting: {len(waiting)}")
        self.served_value.config(text=f"Total Served: {served_total}")
        self.status_label.config(text="Status: Queue information refreshed")
        self.after(REFRESH_INTERVAL_MS, self.refresh)
