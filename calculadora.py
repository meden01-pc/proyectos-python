def calculadora_prom ():
  
    materia = input("ingrese la materia")
    cant_not= int(input("cuantas notas ingresara"))

    notas= [] 
    for i in range (cant_not):
       nota = float(input(f"ingrese la nota {i+1}:"))
       notas.append(nota)

    prom= sum(notas) / cant_not 

    print(f"el promedio de {materia}, es de {prom}")

calculadora_prom ()

