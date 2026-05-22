#:p#
import tkinter as tk
from app.services.queue_service import QueueManager
from app.ui.dashboard import MainDashboardFrame
from app.ui.open_queue import OpenQueueWindow
from app.ui.admin_panel import AdminPanelWindow
from app.utils.constants import QUEUE_DATA_FILE


class QueuingApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simple Queue System")
        self.geometry("440x320")
        self.resizable(False, False)

        self.queue_manager = QueueManager(QUEUE_DATA_FILE)

        self.dashboard_frame = MainDashboardFrame(self, self.queue_manager)
        self.dashboard_frame.pack(fill="both", expand=True)

        controls = tk.Frame(self, pady=10)
        controls.pack(fill="x")

        tk.Button(controls, text="Open Queue Terminal", width=18, command=self.open_queue_terminal).pack(side="left", padx=16)
        tk.Button(controls, text="Open Admin Panel", width=18, command=self.open_admin_panel).pack(side="left", padx=16)

    def open_queue_terminal(self):
        OpenQueueWindow(self, self.queue_manager)

    def open_admin_panel(self):
        AdminPanelWindow(self, self.queue_manager)


if __name__ == "__main__":
    app = QueuingApp()
    app.mainloop()
