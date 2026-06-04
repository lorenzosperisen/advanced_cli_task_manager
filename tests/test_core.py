import unittest
import os
import json

# Configuration d'un fichier de test temporaire via la variable d'environnement
# AVANT d'importer le core pour qu'il prenne bien en compte ce chemin
TEST_FILE = "tasks_test.json"
os.environ["TASKS_FILE_PATH"] = TEST_FILE

from task_manager.core import add_task, delete_task, load_tasks

class TestTaskManager(unittest.TestCase):
    
    def setUp(self):
        """S'exécute AVANT chaque test. On s'assure de repartir d'un fichier vide."""
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)

    def tearDown(self):
        """S'exécute APRÈS chaque test. On nettoie le fichier temporaire."""
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)

    def test_add_task(self):
        """Vérifie qu'une tâche est correctement ajoutée au fichier JSON."""
        # Action
        new_task = add_task("Acheter du lait", "low")
        
        # Vérifications (Assertions)
        self.assertEqual(new_task["description"], "Acheter du lait")
        self.assertEqual(new_task["priority"], "low")
        self.assertEqual(new_task["id"], 1)
        
        # Vérification physique dans le fichier JSON de test
        tasks = load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["description"], "Acheter du lait")

    def test_delete_task(self):
        """Vérifie la suppression d'une tâche existante."""
        # Préparation : on ajoute une tâche à supprimer
        add_task("Tâche à supprimer", "high")
        
        # Action : suppression de la tâche ID 1
        success = delete_task(1)
        
        # Vérifications
        self.assertTrue(success)
        tasks = load_tasks()
        self.assertEqual(len(tasks), 0) # La liste doit être redevenue vide

if __name__ == "__main__":
    unittest.main()