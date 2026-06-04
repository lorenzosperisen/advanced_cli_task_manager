import argparse
import sys
from task_manager.core import add_task, list_tasks, delete_task

def main():
    # Création du parser principal
    parser = argparse.ArgumentParser(
        description="CLI Task Manager - Un gestionnaire de tâches professionnel en ligne de commande."
    )
    
    # Création du sous-système de commandes (subparsers)
    subparsers = parser.add_subparsers(dest="command", help="Commandes disponibles")

    # ---- COMMANDE : add ----
    parser_add = subparsers.add_parser("add", help="Ajouter une nouvelle tâche")
    parser_add.add_argument("description", type=str, help="Description de la tâche")
    parser_add.add_argument(
        "--priority", 
        type=str, 
        choices=["low", "medium", "high"], 
        default="medium", 
        help="Niveau de priorité (par défaut: medium)"
    )

    # ---- COMMANDE : list ----
    parser_list = subparsers.add_parser("list", help="Afficher toutes les tâches")

    # ---- COMMANDE : delete ----
    parser_delete = subparsers.add_parser("delete", help="Supprimer une tâche grâce à son ID")
    parser_delete.add_argument("task_id", type=int, help="L'ID numérique de la tâche à supprimer")

    # Analyse des arguments passés dans le terminal
    args = parser.parse_args()

    # ---- LOGIQUE D'AIGUILLAGE DES COMMANDES ----
    if args.command == "add":
        add_task(args.description, args.priority)
        
    elif args.command == "list":
        tasks = list_tasks()
        if not tasks:
            print("\n Aucune tâche enregistrée pour le moment.")
        else:
            print("\n --- LISTE DES TÂCHES ---")
            for t in tasks:
                print(f"🔹 [ID: {t['id']}] {t['description']} (Priorité: {t['priority']})")
            print("---------------------------\n")
            
    elif args.command == "delete":
        success = delete_task(args.task_id)
        if not success:
            print(f"Échec : Aucune tâche ne possède l'ID {args.task_id}.")
            sys.exit(1) # Quitte le script avec un code d'erreur
            
    else:
        # Si l'utilisateur lance juste 'python task_manager/cli.py' sans commande, on affiche l'aide
        parser.print_help()

if __name__ == "__main__":
    main()