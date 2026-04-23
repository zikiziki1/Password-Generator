import random



letters = "abcdefghijklmnopqrstuvwyz"
numbers = '0123456789'
char = '&@!?'

pick = letters + numbers + char  # source pool, separate variable
    
try:
      nombre = int(input("Combien voulez-vous de caractères dans le mot de passe ?: "))
except ValueError:
      print("Veuillez entrer un nombre valide.")
        
                    # result starts as an empty list
while True:
    password = []
    
    
    for i in range(nombre):
        password.append(random.choice(pick))  # pick from source, append to result
        
    if any(c in char for c in password):
        break

    

print(''.join(password).title())
