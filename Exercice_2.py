
from datetime import datetime
from contextlib import ExitStack


# ==========================================
# PARTIE 1 : CLASSE CONNECTION MANAGER
# ==========================================

class ConnectionManager:

    def __init__(self, service_name):
        self.service_name = service_name
        self.connected = False

    def __enter__(self):

        # Établir la connexion
        self.connected = True

        message = (
            f"[{datetime.now()}] "
            f"Connexion à {self.service_name} établie."
        )

        print(message)

        return self

    def execute(self, operation):

        if not self.connected:
            raise ConnectionError("Connexion non établie")

        print(f"Exécution : {operation}")

    def __exit__(self, exc_type, exc_value, traceback):

        # Déconnexion automatique
        self.connected = False

        print(
            f"[{datetime.now()}] "
            f"Déconnexion de {self.service_name}."
        )

        # Vérifier si une erreur s'est produite
        if exc_type is not None:

            print(
                f"Erreur détectée : "
                f"{exc_type.__name__} — {exc_value}"
            )

        # Ne pas masquer l'exception
        return False


# ==========================================
# PARTIE 2 : CONNEXION + FICHIER DE LOG
# ==========================================

def traitement_normal():

    print("\n========== TRAITEMENT NORMAL ==========")

    with ExitStack() as stack:

        # Ouvrir le fichier de log
        log = stack.enter_context(
            open("log.txt", "a", encoding="utf-8")
        )

        print("Fichier log ouvert.")

        # Établir la connexion
        conn = stack.enter_context(
            ConnectionManager("Serveur X")
        )

        # Effectuer une opération
        conn.execute("Récupération des données")

        # Enregistrer l'opération dans le fichier
        log.write(
            f"[{datetime.now()}] "
            f"Tâche effectuée sur {conn.service_name}\n"
        )

        log.flush()

        print("Opération enregistrée dans le log.")

    # Les deux ressources sont fermées automatiquement
    print("Toutes les ressources sont fermées.")


# ==========================================
# PARTIE 3 : SIMULATION D'UNE ERREUR
# ==========================================

def traitement_avec_erreur():

    print("\n========== SIMULATION D'ERREUR ==========")

    try:

        with ExitStack() as stack:

            # Ouvrir le fichier de log
            log = stack.enter_context(
                open("log.txt", "a", encoding="utf-8")
            )

            # Connexion à la base de données
            conn = stack.enter_context(
                ConnectionManager("Base Y")
            )

            # Effectuer une opération
            conn.execute("Modification des données")

            # Enregistrer dans le log
            log.write(
                f"[{datetime.now()}] "
                f"Traitement de {conn.service_name}\n"
            )

            log.flush()

            # Provoquer volontairement une erreur
            raise RuntimeError("Erreur de traitement")

    except RuntimeError as e:

        print(f"Exception récupérée : {e}")

    print("Fin du traitement avec erreur.")


# ==========================================
# PARTIE 4 : PROGRAMME PRINCIPAL
# ==========================================

if __name__ == "__main__":

    # Test normal
    traitement_normal()

    # Test avec exception
    traitement_avec_erreur()

    print("\n========== FIN DU PROGRAMME ==========")
