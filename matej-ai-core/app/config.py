import os

NAS_ASSISTANT_TOKEN = os.getenv("NAS_ASSISTANT_TOKEN")

if not NAS_ASSISTANT_TOKEN:
    raise RuntimeError("Chybí NAS_ASSISTANT_TOKEN v prostředí")
