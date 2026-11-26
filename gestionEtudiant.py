etudiants = []

def menu():
    print('1: Ajouter un etudiant')
    print('2: Afficher tous les etudiants')
    print('3: Rechercher un etudiant par son nom')
    print('4: Calculer la moyenne des notes d\'un etudiant')
    print('0: Quitter le programme')

def ajouter_etudiant():
    nom = input('Entrer votre nom: ')
    age = int(input('Saisissez votre age: '))
    filiere = input('Saisissez votre filiere: ')
    devoir = float(input('Saisissez votre note de devoir: '))
    examen = float(input('Saisissez votre note d\'examen: '))

    etudiant = {
        'nom': nom,
        'age': age,
        'filiere': filiere,
        'notes': [devoir, examen]
    }

    etudiants.append(etudiant)
    print("Etudiant bien enregistré")

def afficher_etudiant():
    print('Affichage des etudiants')
    for etudiant in etudiants:
        print(
            'Nom :', etudiant['nom'],
            'Age :', etudiant['age'],
            'Filiere :', etudiant['filiere'],
            'Notes :', etudiant['notes']
        )

def rechercher_etudiant():
    nom = input('Saisissez le nom de l\'etudiant à rechercher:')
    for etudiant in etudiants:
        if nom == etudiant['nom']:
            print(
                'Nom :', etudiant['nom'],
                'Age :', etudiant['age'],
                'Filiere :', etudiant['filiere'],
                'Notes :', etudiant['notes']
            )
            return
    print('Etudiant non trouvé')

def calculer_moyenne():
    nom = input('Saisissez le nom de l\'etudiant: ')
    for etudiant in etudiants:
        if nom == etudiant['nom']:
            moyenne = etudiant['notes'][0] * 0.4 + etudiant['notes'][1] * 0.6
            print('La moyenne de l\'étudiant est', moyenne)
            return
    print('Etudiant non trouvé')
