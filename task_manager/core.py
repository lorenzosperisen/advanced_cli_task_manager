import json
import os
from task_manager.logger import setup_logger

# Récupère le chemin du fichier depuis la variable d'environnement, ou utilise "tasks.json" par défaut
TASKS_FILE = os.getenv("TASKS_FILE_PATH", "tasks.json")
logger = setup_logger()

def load_tasks():
    """Charge les tâches depuis le fichier JSON. Renvoie une liste vide si le fichier n'existe pas."""
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        logger.error(f"Le fichier {TASKS_FILE} est corrompu.")
        return []

def save_tasks(tasks):
    """Sauvegarde la liste des tâches dans le fichier JSON."""
    try:
        with open(TASKS_FILE, 'w', encoding='utf-8') as f:
            json.dump(tasks, f, indent=4, ensure_ascii=False)
    except Exception as e:
        logger.error(f"Erreur lors de la sauvegarde dans {TASKS_FILE} : {e}")

def add_task(description, priority="medium"):
    """Ajoute une nouvelle tâche avec un ID auto-incrémenté."""
    tasks = load_tasks()
    
    # Génère un ID unique (le max actuel + 1, ou 1 si la liste est vide)
    task_id = max([t['id'] for t in tasks], default=0) + 1
    
    new_task = {
        "id": task_id,
        "description": description,
        "priority": priority
    }
    
    tasks.append(new_task)
    save_tasks(tasks)
    logger.info(f"Tâche ajoutée avec succès [ID: {task_id}] - {description} (Priorité: {priority})")
    return new_task

def list_tasks():
    """Renvoie la liste de toutes les tâches en cours."""
    tasks = load_tasks()
    logger.info(f"Consultation de la liste des tâches ({len(tasks)} trouvées).")
    return tasks

def delete_task(task_id):
    """Supprime une tâche par son ID. Renvoie True si supprimée, False sinon."""
    tasks = load_tasks()
    # On filtre pour garder tout sauf la tâche à supprimer
    updated_tasks = [t for t in tasks if t['id'] != int(task_id)]
    
    if len(tasks) == len(updated_tasks):
        logger.warning(f"Tentative de suppression échouée : Aucun tâche trouvée avec l'ID {task_id}")
        return False
        
    save_tasks(updated_tasks)
    logger.info(f"Tâche [ID: {task_id}] supprimée avec succès.")
    return True