def add(a):
    a+=1
    print(a)
    if a<10:
     add(a)
add(2)
#tp
def voyell(mot):
   compteur=0
   voyell_mot=['a','e','i','o', 'u', 'y']
   mot= input('entrez un mot: ')
   for lettre in mot:
      if lettre in voyell_mot:
         compteur+=1
         print("le mot {} contient {} voyelles".format(mot, compteur))
voyell('mot')