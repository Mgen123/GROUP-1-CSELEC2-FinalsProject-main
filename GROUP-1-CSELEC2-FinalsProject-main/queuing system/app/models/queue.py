from dataclasses import dataclass
from typing import List, Optional


@dataclass
class QueueState:
    next_ticket: int
    waiting: List[int]
    current: Optional[int]
    served_total: int
