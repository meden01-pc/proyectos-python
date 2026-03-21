import random
ops=["tijera","papel","piedra"]
pc= random.choice(ops)

usuario=(input("ingrese entre piedras papel o tijera cual escoje:").lower())

print(f"tu elegiste {usuario} y la pc eligio {pc}")   

if usuario==pc:
    print("empate")
elif usuario=="tijera" and pc=="papel":
    print("ganaste")
elif usuario=="papel" and pc=="piedra":
    print("ganaste")     
elif usuario=="piedra" and pc=="tijera":
    print("ganaste") 
else:
    print("perdiste")      

