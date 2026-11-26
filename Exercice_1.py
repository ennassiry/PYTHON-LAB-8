
from pathlib import Path


class TempFileWriter:

    def __enter__(self):
        # Définir le chemin du fichier
        self.filepath = Path("temp.txt")

        # Ouvrir le fichier en mode écriture
        self.f = self.filepath.open("w", encoding="utf-8")

        print("Ouverture du fichier...")

        # Retourner le fichier pour l'utiliser avec 'as f'
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):

        # Fermer le fichier
        self.f.close()
        print("Fermeture du fichier...")

        # Supprimer le fichier temporaire
        if self.filepath.exists():
            self.filepath.unlink()
            print("Suppression du fichier...")

        # False signifie qu'une éventuelle exception
        # sera propagée normalement
        return False


# Utilisation du gestionnaire de contexte
with TempFileWriter() as f:
    f.write("Bonjour Python !\n")
    f.write("Apprentissage des gestionnaires de contexte.\n")

print("Fin du programme.")
