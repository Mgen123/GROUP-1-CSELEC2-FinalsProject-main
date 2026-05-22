import json
from pathlib import Path
from datetime import date

DEFAULT_STATE = {
    "next_ticket": 1,
    "waiting": [],
    "current": None,
    "served_total": 0,
    "daily_limit": None,
    "current_daily_count": 0,
    "last_reset_date": str(date.today()),
}


class QueueDatabase:
    def __init__(self, file_path):
        self.path = Path(file_path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.state = self._load_state()

    def _load_state(self):
        if not self.path.exists():
            self._save_state(DEFAULT_STATE.copy())
            return DEFAULT_STATE.copy()

        try:
            with self.path.open("r", encoding="utf-8") as handle:
                data = json.load(handle)
        except (json.JSONDecodeError, OSError):
            data = DEFAULT_STATE.copy()

        return self._normalize(data)

    def _normalize(self, data):
        return {
            "next_ticket": int(data.get("next_ticket", 1)),
            "waiting": [int(item) for item in data.get("waiting", [])],
            "current": data.get("current"),
            "served_total": int(data.get("served_total", 0)),
            "daily_limit": data.get("daily_limit"),
            "current_daily_count": int(data.get("current_daily_count", 0)),
            "last_reset_date": data.get("last_reset_date", str(date.today())),
        }

    def _save_state(self, state):
        with self.path.open("w", encoding="utf-8") as handle:
            json.dump(state, handle, indent=2)
        self.state = state

    def get_state(self):
        return self.state.copy()

    def _check_and_reset_daily_limit(self):
        """Check if a new day has started and reset the daily count."""
        today = str(date.today())
        if self.state.get("last_reset_date") != today:
            self.state["current_daily_count"] = 0
            self.state["last_reset_date"] = today
            self._save_state(self.state)

    def issue_ticket(self):
        self._check_and_reset_daily_limit()
        
        # Check if daily limit has been reached
        daily_limit = self.state.get("daily_limit")
        current_count = self.state.get("current_daily_count", 0)
        if daily_limit is not None and current_count >= daily_limit:
            return None  # Daily limit reached
        
        ticket = self.state["next_ticket"]
        self.state["waiting"].append(ticket)
        self.state["next_ticket"] += 1
        self.state["current_daily_count"] += 1
        self._save_state(self.state)
        return ticket

    def call_next(self):
        if self.state["current"] is not None:
            return self.state["current"]
        if not self.state["waiting"]:
            return None
        self.state["current"] = self.state["waiting"].pop(0)
        self._save_state(self.state)
        return self.state["current"]

    def complete_current(self):
        current = self.state["current"]
        if current is None:
            return None
        self.state["served_total"] += 1
        self.state["current"] = None
        self._save_state(self.state)
        return current

    def set_daily_limit(self, limit):
        self.state["daily_limit"] = limit
        self._save_state(self.state)

    def reset_queue(self):
        self.state = DEFAULT_STATE.copy()
        self._save_state(self.state)
