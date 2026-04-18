import json
import datetime
import os


class AuditLogger:

    def __init__(self):
        self.logs = []
        self.filepath = "logs/audit_log.json"

    def log(self, ticket_id, step, status, data=None, error=None):

        entry = {
            "timestamp": datetime.datetime.utcnow().isoformat(),
            "ticket_id": ticket_id,
            "step": step,
            "status": status,
            "data": data,
            "error": error
        }

        self.logs.append(entry)

    def save(self):
        os.makedirs("logs", exist_ok=True)

        with open(self.filepath, "w") as f:
            json.dump(self.logs, f, indent=2)


logger = AuditLogger()