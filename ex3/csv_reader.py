
class CsvException(Exception):
    """Exception de base pour les erreurs CSV."""
    pass


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):
    articles = []

    try:
        with open(chemin, "r", encoding="utf-8") as fichier:

            for numero, ligne in enumerate(fichier, start=1):

                # Ignorer les lignes vides
                if not ligne.strip():
                    continue

                colonnes = ligne.strip().split(";")

                # Vérifier le nombre de colonnes
                if len(colonnes) != 3:
                    raise LigneInvalideException(
                        f"Ligne {numero} : 3 colonnes sont attendues."
                    )

                id_article, nom, prix = colonnes

                # Vérifier les champs obligatoires
                if not id_article.strip() or not nom.strip():
                    raise LigneInvalideException(
                        f"Ligne {numero} : champ vide."
                    )

                # Vérifier si le prix est numérique
                try:
                    prix = float(prix)
                except ValueError:
                    raise LigneInvalideException(
                        f"Ligne {numero} : le prix doit être numérique."
                    )

                # Vérifier si le prix est positif
                if prix <= 0:
                    raise PrixNegatifException(
                        f"Ligne {numero} : le prix doit être supérieur à 0."
                    )

                article = {
                    "id": id_article,
                    "nom": nom,
                    "prix": prix
                }

                articles.append(article)

    except FileNotFoundError:
        raise FichierIntrouvableException(
            f"Le fichier '{chemin}' est introuvable."
        )

    return articles
