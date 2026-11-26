etudiant={
    "nom": "Ali",
    "age": 20,
    "filiere": "informatique",
    "note": 15.5
}
print(etudiant)
print(etudiant['nom'])
print('la note de l\'etudiant est', etudiant.get('note'))
etudiant['email']='jefffgng@gmail.com'
print(etudiant)
etudiant.pop('note')
print(etudiant)
del etudiant['age']
print(etudiant)
print(etudiant.keys())
print(etudiant.values())
print(etudiant.items())


favorite_languages={
    'jean': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python'    
}

for name in favorite_languages.keys():
    print(name.title())

