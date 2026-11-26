etudiant={
    "nom": "Carine",
    "age": 23,
    "filiere": "Communication",
    "note": 17,
    "niveau": "L3",
}
note = etudiant['note']
if note >= 16:
    print('Mention excellente')
elif note >= 14 and note < 16:
    print('Mention Très bien')
elif note >= 12 and note < 14:
     print('Mention  Bien')
elif note >= 10 and note < 12:
    print('Mention  Passable')
else:
    print('TU n\'as pas honte?')

#////
if note >= 10 and etudiant["age"] <= 25:
    print('Vous etes admis(e)')
else:
    print('ajournée')
#4
match etudiant["niveau"]:
    case 'L1':
        print('Niveau licence 1')
    case 'L2':
        print('Niveau licence 2')
    case 'L3':
        print('Niveau licence 3')
    case _:
        print('Niveau inconnu')