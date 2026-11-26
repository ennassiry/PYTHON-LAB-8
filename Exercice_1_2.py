
from pathlib import Path
from contextlib import contextmanager


@contextmanager
def temp_file():

    # Définir le chemin
    path = Path("temp.txt")

    # Ouvrir le fichier
    f = path.open("w", encoding="utf-8")

    print("Ouverture du fichier...")

    try:
        # Transmettre le fichier au bloc with
        yield f

    finally:
        # Cette partie s'exécute même en cas d'erreur
        f.close()
        print("Fermeture du fichier...")

        # Supprimer le fichier
        if path.exists():
            path.unlink()
            print("Suppression du fichier...")


# Utilisation
with temp_file() as f:
    f.write("Bonjour depuis contextlib !\n")
    f.write("Deuxième ligne.\n")

print("Fin du programme.")
