from app.database.db_manager import QueueDatabase


class QueueManager:
    def __init__(self, data_file):
        self.db = QueueDatabase(data_file)

    def get_state(self):
        return self.db.get_state()

    def issue_ticket(self):
        return self.db.issue_ticket()

    def call_next(self):
        return self.db.call_next()

    def complete_current(self):
        return self.db.complete_current()

    def get_waiting_list(self):
        return self.db.get_state().get("waiting", [])

    def set_daily_limit(self, limit):
        return self.db.set_daily_limit(limit)

    def get_daily_limit(self):
        return self.db.get_state().get("daily_limit")
    
    def get_current_daily_count(self):
        return self.db.get_state().get("current_daily_count", 0)

    def reset_queue(self):
        return self.db.reset_queue()
