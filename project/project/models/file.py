from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4

@dataclass
class FileRecord:
    id: str = field(default_factory=lambda: str(uuid4()))
    name: str = ""
    uploader_id: str = ""
    uploaded_at: datetime = field(default_factory=datetime.utcnow)

    @property
    def path(self) -> str:
        return f"files/{self.id}"
