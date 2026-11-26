from random import randint


print('vous etes le client ')
for num_client in range(1, 6):
    print(f'vous le client n°{num_client}')
#blacklist
blacklist = ['jefffgng@gmail.com', 'faroukgng@gmail.com']
emails= ['jefffgng@gmail.com', 'faroukgng@gmail.com', 'ismaelgng@gmail.com']
for email in emails:
    if email in blacklist:
        print('email {} interdit envoie impossible'.format(email))
        break
    print('email envoyé à',email)


#while: tant qu'une condition est vraie 
#salarié 1500$ / mois
salary = 1500
while salary< 2000:
    salary+=120
    print('votre salaire est de ', salary)


suscribers_count = 2500
months= 0

while months < 24:
  suscribers_count *=1.10
  print("vous avez actuellement {} abonnés !".format(suscribers_count))
  months +=1

#tp
just_price = randint(1,1000)

running = True
while running:
    user_price=int(input('entrez un prix'))
    if user_price== just_price:
        print("vous avez trouvé le juste prix")
        running= False
    elif user_price > just_price:
        print("c'est moins")
    elif user_price<<just_price:
        print("c'est plus")
print("fin du jeu")
