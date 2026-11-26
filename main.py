import gestionEtudiant
while True:
    gestionEtudiant.menu()
    choix=input('fais ton choix:')
    match choix:
        case '0':
            print('Merci d\'avoir utilisé notre application')
            break
        case '1':
            gestionEtudiant.ajouter_etudiant()
            print(gestionEtudiant.etudiants)

        case '2':
            gestionEtudiant.afficher_etudiant()

        case '3':
            gestionEtudiant.rechercher_etudiant()
            
        case '4':
            gestionEtudiant.calculer_moyenne()