
import csv
from datetime import datetime
from contextlib import ExitStack
from pathlib import Path


# ==========================================
# CONFIGURATION DES FICHIERS
# ==========================================

BASE_DIR = Path(__file__).parent

CSV_FILE = BASE_DIR / "operations.csv"
LOG_FILE = BASE_DIR / "journal.log"


# ==========================================
# CREATION AUTOMATIQUE DU FICHIER CSV
# ==========================================

def creer_csv():

    if not CSV_FILE.exists():

        with open(
            CSV_FILE,
            "w",
            encoding="utf-8",
            newline=""
        ) as f:

            writer = csv.writer(f)

            writer.writerow(["operation"])
            writer.writerow(["connexion"])
            writer.writerow(["lecture"])
            writer.writerow(["modification"])
            writer.writerow(["suppression"])
            writer.writerow(["deconnexion"])

        print("Fichier operations.csv cree.")


# ==========================================
# CLASSE BATCH PROCESSOR
# ==========================================

class BatchProcessor:

    def __init__(self, csv_file, log_file):

        self.csv_file = csv_file
        self.log_file = log_file

        self.stack = None
        self.csv_reader = None
        self.log = None

    # ======================================
    # ENTREE DANS LE WITH
    # ======================================

    def __enter__(self):

        self.stack = ExitStack()

        try:

            # Ouvrir le fichier CSV
            csv_file = self.stack.enter_context(
                open(
                    self.csv_file,
                    "r",
                    encoding="utf-8",
                    newline=""
                )
            )

            # Ouvrir le fichier journal
            self.log = self.stack.enter_context(
                open(
                    self.log_file,
                    "a",
                    encoding="utf-8"
                )
            )

            # Creer le lecteur CSV
            self.csv_reader = csv.reader(csv_file)

            # Enregistrer le debut du traitement
            self.log.write(
                f"\n[{datetime.now()}] "
                f"Debut du traitement : {self.csv_file.name}\n"
            )

            self.log.flush()

            print("Fichiers ouverts avec succes.")

            return self

        except (OSError, csv.Error) as e:

            print(f"Erreur lors de l'ouverture : {e}")

            # Fermer les ressources deja ouvertes
            self.stack.close()

            raise

    # ======================================
    # TRAITEMENT DES OPERATIONS
    # ======================================

    def traiter(self):

        try:

            for ligne in self.csv_reader:

                # Ignorer les lignes vides
                if not ligne:
                    continue

                operation = ligne[0].strip()

                if not operation:
                    continue

                # Ignorer l'entete du CSV
                if operation.lower() == "operation":
                    continue

                print(f"Traitement de : {operation}")

                # Simulation du traitement
                resultat = operation.upper()

                print(f"Resultat : {resultat}")

                # Enregistrer dans le journal
                self.log.write(
                    f"[{datetime.now()}] "
                    f"Operation : {operation} "
                    f"| Resultat : {resultat}\n"
                )

                self.log.flush()

        except (OSError, csv.Error, UnicodeError) as e:

            print(f"Erreur durant le traitement : {e}")

            raise

    # ======================================
    # SORTIE DU WITH
    # ======================================

    def __exit__(self, exc_type, exc_value, traceback):

        try:

            # Journaliser la fin du traitement
            if exc_type is None:

                self.log.write(
                    f"[{datetime.now()}] "
                    f"Fin du traitement avec succes.\n"
                )

            else:

                self.log.write(
                    f"[{datetime.now()}] "
                    f"Echec du traitement : "
                    f"{exc_type.__name__} - {exc_value}\n"
                )

            self.log.flush()

        except OSError as e:

            print(f"Erreur d'ecriture du journal : {e}")

            # Ne pas masquer une exception deja presente
            if exc_type is None:
                raise

        finally:

            # Fermer automatiquement les deux fichiers
            self.stack.close()

            print("Fermeture des fichiers terminee.")

        # Laisser les exceptions se propager
        return False


# ==========================================
# PROGRAMME PRINCIPAL
# ==========================================

if __name__ == "__main__":

    try:

        # Creer le CSV s'il n'existe pas
        creer_csv()

        print("\n========== BATCH PROCESSOR ==========\n")

        # Utilisation du gestionnaire de contexte
        with BatchProcessor(
            CSV_FILE,
            LOG_FILE
        ) as processor:

            processor.traiter()

        print("\nTraitement termine avec succes.")

    except FileNotFoundError as e:

        print(f"Fichier introuvable : {e}")

    except PermissionError as e:

        print(f"Permission refusee : {e}")

    except (OSError, csv.Error, UnicodeError) as e:

        print(f"Erreur de fichier : {e}")

    except Exception as e:

        print(f"Erreur inattendue : {e}")

    finally:

        print("\n========== FIN DU PROGRAMME ==========")
