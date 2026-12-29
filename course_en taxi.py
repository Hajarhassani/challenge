prix = float(input("prix au compteur : "))
heure = int(input("heure (0 a 23) : "))
if prix < 0 or heure < 0 or heure > 23:
    print("erreur")
elif heure >= 20 or heure < 6 :
    total = prix * 1.5
    print(f"a payer : {total:.2f} DH")
else:
    print(f"a payer : {prix:.2f} DH")