import os

# Centralisation des variables de configuration de l'application
TASKS_FILE_PATH = os.getenv("TASKS_FILE_PATH", "tasks.json")
DEFAULT_LOG_FILE = "task_manager.log"