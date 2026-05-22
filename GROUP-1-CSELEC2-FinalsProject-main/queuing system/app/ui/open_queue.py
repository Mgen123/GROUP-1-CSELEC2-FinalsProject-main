import tkinter as tk
from app.utils.constants import REFRESH_INTERVAL_MS


class OpenQueueWindow(tk.Toplevel):
    def __init__(self, parent, queue_manager):
        super().__init__(parent)
        self.title("Open Queue Terminal")
        self.geometry("360x240")
        self.resizable(False, False)
        self.queue_manager = queue_manager

        header = tk.Label(self, text="User Ticket Terminal", font=(None, 16, "bold"))
        header.pack(pady=(16, 12))

        self.ticket_label = tk.Label(self, text="Press the button to get a ticket", font=(None, 14), wraplength=320)
        self.ticket_label.pack(pady=8)

        self.waiting_label = tk.Label(self, text="Waiting in queue: 0", font=(None, 12))
        self.waiting_label.pack(pady=8)

        action_button = tk.Button(self, text="Get Ticket", font=(None, 12), width=16, command=self.request_ticket)
        action_button.pack(pady=12)

        self.message_label = tk.Label(self, text="", font=(None, 11), fg="green", wraplength=320)
        self.message_label.pack(pady=8)

        self.refresh()

    def request_ticket(self):
        ticket = self.queue_manager.issue_ticket()
        if ticket is None:
            self.ticket_label.config(text="Daily Limit Reached")
            self.message_label.config(text="The daily ticket limit has been reached. Please try again tomorrow.", fg="red")
        else:
            self.ticket_label.config(text=f"Your Ticket: T-{ticket:03d}")
            self.message_label.config(text="Please wait until your ticket is called.", fg="green")
        self.refresh()

    def refresh(self):
        waiting = len(self.queue_manager.get_waiting_list())
        self.waiting_label.config(text=f"Waiting in queue: {waiting}")
        self.after(REFRESH_INTERVAL_MS, self.refresh)
