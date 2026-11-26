for x in range(1,11):
    print(x)
print('autr')
for x in range(1,21):
    if x % 2 != 0:
        continue
    print(x)

print('3')
mot=''

while mot != 'python':
    mot= input('Saisi un mot :\n')
    if mot== 'python':
        print('Mot correct')
        break
print('question 4')
nombre=5
while nombre >= 1:
    print(nombre)
    nombre -= 1

print('question 5')

while True:
    nombre= int(input('saisir un nombre'))
    if nombre < 0:
        print('FIN DU PROGRAMME')
        break
    else:
        print(nombre*nombre)