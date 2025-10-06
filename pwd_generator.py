import random

long = 40
caractere_min = "abcdefghijklmnopqrstuvwxyz"
caractere_max = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
symbols = "?!@()[]"
numbers = "0123456789"

choices = input("Que voulez vous ? (* pour tout) : ")

if choices == "*":
    caract = caractere_min + caractere_max + symbols + numbers

pwd = ""

for i in range(long // 4):
    x = ""
    for j in range(4):
        x += caract[random.randint(0, (len(caract) - 1))]
    
    pwd += x
    pwd += "_"

print("\nVotre mot de passe est :\n\n", pwd[:-1],"\n")