#  File Integrity Checker (SHA-256)

Ce projet est un petit outil Python qui calcule l’empreinte **SHA-256** de chaque fichier d’un répertoire afin de vérifier leur intégrité.  
Il peut être utilisé pour détecter des fichiers modifiés ou corrompus.

---

##  Fonctionnalités
- Parcours récursif d’un répertoire.
- Calcul du **hash SHA-256** pour chaque fichier.
- Affichage du chemin du fichier et de son empreinte.
- Vérifie que le chemin fourni correspond bien à un dossier existant.

---

##  Prérequis
- **Python 3.7+**
- Aucun package externe requis (uniquement la librairie standard `hashlib` et `os`).

---

## ⚙ Installation
Clone ce dépôt puis place-toi dans le dossier du projet :
```bash
git clone https://github.com/<ton-user>/<ton-repo>.git
cd <ton-repo>
