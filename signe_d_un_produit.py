a = int(input("premier nombre : "))
b = int(input("dexieme nombre : "))
if (a > 0 and b < 0) :
    print("produit negatif")
elif (a > 0 and b > 0) or (a < 0 and b < 0 ) :
    print("produit positif")
else : 
    print("produit nul")