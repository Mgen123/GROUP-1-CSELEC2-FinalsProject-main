import tkinter as tk
from app.utils.constants import ADMIN_PASSWORD, ADMIN_USERNAME, REFRESH_INTERVAL_MS


class AdminPanelWindow(tk.Toplevel):
    def __init__(self, parent, queue_manager):
        super().__init__(parent)
        self.title("Admin Panel")
        self.geometry("420x380")
        self.resizable(False, False)
        self.queue_manager = queue_manager

        self.login_frame = tk.Frame(self, padx=16, pady=16)
        self.admin_frame = tk.Frame(self, padx=16, pady=16)

        self._build_login_view()
        self.login_frame.pack(fill="both", expand=True)

    def _build_login_view(self):
        title = tk.Label(self.login_frame, text="Admin Login", font=(None, 16, "bold"))
        title.pack(pady=(0, 14))

        tk.Label(self.login_frame, text="Username:").pack(anchor="w")
        self.username_entry = tk.Entry(self.login_frame)
        self.username_entry.pack(fill="x", pady=(0, 8))

        tk.Label(self.login_frame, text="Password:").pack(anchor="w")
        self.password_entry = tk.Entry(self.login_frame, show="*")
        self.password_entry.pack(fill="x", pady=(0, 10))

        self.login_message = tk.Label(self.login_frame, text="", fg="red")
        self.login_message.pack(pady=(0, 8))

        login_button = tk.Button(self.login_frame, text="Login", width=12, command=self._attempt_login)
        login_button.pack(pady=(0, 12))

    def _attempt_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            self.login_frame.pack_forget()
            self._build_admin_view()
            self.admin_frame.pack(fill="both", expand=True)
            self._refresh_dashboard()
        else:
            self.login_message.config(text="Invalid username or password")

    def _build_admin_view(self):
        title = tk.Label(self.admin_frame, text="Admin Dashboard", font=(None, 16, "bold"))
        title.pack(pady=(0, 12))

        self.current_label = tk.Label(self.admin_frame, text="Now Serving: None", font=(None, 14))
        self.current_label.pack(pady=8, fill="x")

        self.waiting_count_label = tk.Label(self.admin_frame, text="Waiting: 0", font=(None, 12))
        self.waiting_count_label.pack(pady=4, fill="x")

        self.served_total_label = tk.Label(self.admin_frame, text="Total Served: 0", font=(None, 12))
        self.served_total_label.pack(pady=(0, 12), fill="x")

        button_frame = tk.Frame(self.admin_frame)
        button_frame.pack(pady=(0, 12))

        tk.Button(button_frame, text="Call Next", width=12, command=self._call_next).grid(row=0, column=0, padx=6)
        tk.Button(button_frame, text="Complete", width=12, command=self._complete_current).grid(row=0, column=1, padx=6)
        tk.Button(button_frame, text="Reset", width=12, command=self._reset_queue).grid(row=0, column=2, padx=6)

        limit_frame = tk.Frame(self.admin_frame)
        limit_frame.pack(pady=8, fill="x")

        tk.Label(limit_frame, text="Daily Limit:").pack(side="left", padx=(0, 8))

        self.limit_var = tk.StringVar(value="Unlimited")
        limit_dropdown = tk.OptionMenu(limit_frame, self.limit_var,
            "Unlimited", "5", "10", "20", "50", "100",
            command=self._set_daily_limit)
        limit_dropdown.pack(side="left")

        queue_label = tk.Label(self.admin_frame, text="Waiting Queue", font=(None, 14, "bold"))
        queue_label.pack(pady=(8, 4), anchor="w")

        self.waiting_listbox = tk.Listbox(self.admin_frame, height=8, font=(None, 11))
        self.waiting_listbox.pack(fill="both", expand=True)

        self.admin_message = tk.Label(self.admin_frame, text="", fg="green", anchor="w")
        self.admin_message.pack(fill="x", pady=(8, 0))

    def _call_next(self):
        next_ticket = self.queue_manager.call_next()
        if next_ticket is None:
            self.admin_message.config(text="No waiting tickets available to call.")
        else:
            self.admin_message.config(text=f"Now serving T-{next_ticket:03d}")
        self._refresh_dashboard()

    def _complete_current(self):
        current = self.queue_manager.complete_current()
        if current is None:
            self.admin_message.config(text="No ticket is currently being served.")
        else:
            self.admin_message.config(text=f"Ticket T-{current:03d} completed.")
        self._refresh_dashboard()

    def _set_daily_limit(self, value):
        limit = None if value == "Unlimited" else int(value)
        self.queue_manager.set_daily_limit(limit)
        self.admin_message.config(text=f"Daily limit set to {value}")
        self._refresh_dashboard()

    def _reset_queue(self):
        self.queue_manager.reset_queue()
        self.admin_message.config(text="Queue has been reset to initial state.")
        self._refresh_dashboard()

    def _refresh_dashboard(self):
        state = self.queue_manager.get_state()
        current = state.get("current")
        waiting = state.get("waiting", [])
        served = state.get("served_total", 0)
        daily_count = state.get("current_daily_count", 0)
        daily_limit = state.get("daily_limit")

        self.current_label.config(text=f"Now Serving: {'T-' + str(current).zfill(3) if current else 'None'}")
        
        # Show daily count with limit if set
        if daily_limit is not None:
            self.waiting_count_label.config(text=f"Waiting: {len(waiting)} | Daily Tickets: {daily_count}/{daily_limit}")
        else:
            self.waiting_count_label.config(text=f"Waiting: {len(waiting)} | Daily Tickets: {daily_count}")
        
        self.served_total_label.config(text=f"Total Served: {served}")

        self.waiting_listbox.delete(0, tk.END)
        for ticket in waiting:
            self.waiting_listbox.insert(tk.END, f"T-{ticket:03d}")

        self.after(REFRESH_INTERVAL_MS, self._refresh_dashboard)
