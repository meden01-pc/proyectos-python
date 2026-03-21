agenda = []

def  ag_contacto():
   nom=input("ingrese nombre del contacto:")  
   telef=input("ingrese numero del contacto: ")
   email=input("ingrese email del contacto:")

   contacto= {
    "nombre" : nom,
    "telefono" : telef,
    "email": email
    }

   agenda.append(contacto)     

   print("contacto agregado ")   

def ver_contactos():
    if len(agenda)==0:
        print("no hay ningun contacto agregado..")
    else:
        for contacto in agenda:
            print(f"Nombre: {contacto['nombre']}") 
            print(f"Telefono: {contacto['telefono']}")  
            print(f"email: {contacto['email']}")
            print("------")


def bus_contacto():
    nom=input("ingrese el nombre del contacto que busca: ")
    encontrado=False
    for contacto in agenda:
        if contacto ["nombre"] == nom:
            print(f"Nombre: {contacto['nombre']}") 
            print(f"Telefono: {contacto['telefono']}")  
            print(f"email: {contacto['email']}")
            print("------")
            encontrado=True
    if not encontrado:
        print("No se encontro el contacto")

def elim_contacto ():
    nom= input("ingrese el contacto a eliminar:")
    encontrado=False
    for contacto in agenda:
     if contacto["nombre"] == nom:
              agenda.remove(contacto)
     print("contacto eliminado")
     encontrado=True
    if not encontrado:
            print("no se encontro al contacto")



while True:
    print ("\n ===== Agenda de Contactos =====")
    print (" 1. Agregar Contacto")
    print (" 2. Ver todos los Contactos")
    print (" 3. Buscar Contacto")
    print (" 4. Eliminar contacto")
    print (" 5. Salir")

    opcion= input("ingrese una opcion: ")

    if opcion == "5":
        print ("hasta luego")
        break    
    elif   opcion== "1":
        ag_contacto() 
    elif opcion== "2":
        ver_contactos()
    elif opcion== "3":
        bus_contacto()
    elif opcion== "4":
        elim_contacto()
        



  