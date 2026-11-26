
from contextlib import ExitStack


# Liste des fichiers à ouvrir
paths = ["a.txt", "b.txt", "c.txt"]

print("Début du programme")

# ExitStack gère plusieurs ressources
with ExitStack() as stack:

    files = []

    # Ouvrir tous les fichiers
    for path in paths:

        f = stack.enter_context(
            open(path, "w", encoding="utf-8")
        )

        files.append(f)

        print(f"Ouverture de {path}")

    # Écrire dans chaque fichier
    for f in files:
        f.write("Bonjour, ceci est un test.\n")

    print("Écriture terminée")

# Tous les fichiers sont fermés automatiquement
print("Tous les fichiers sont fermés.")

print("Fin du programme")
