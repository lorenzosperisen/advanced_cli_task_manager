import logging
import os

def setup_logger(log_file="task_manager.log"):
    log_directory = "logs"
    
    # Crée le dossier 'logs' s'il n'existe pas déjà
    if not os.path.exists(log_directory):
        os.makedirs(log_directory)
        
    log_path = os.path.join(log_directory, log_file)
    
    # Récupération ou création du logger
    logger = logging.getLogger("task_manager")
    
    # Évite d'ajouter plusieurs fois les mêmes handlers si setup_logger est appelé ailleurs
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        
        # Format des logs : Date - Nom - Niveau - Message
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        
        # Handler pour écrire dans le fichier de log
        file_handler = logging.FileHandler(log_path)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
        # Handler pour afficher aussi les logs dans le terminal (optionnel mais super pratique)
        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)

    return logger