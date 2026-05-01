from enum import Enum
from typing import Dict, List


class BookStatus(str, Enum):
    available = "available"
    borrowed = "borrowed"


books_db: List[Dict] = []
