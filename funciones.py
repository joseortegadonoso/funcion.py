def calcular_promedio(notas):
    suma = 0
    for elemnto in notas:
        largo = len(notas)
        suma += elemnto
        promedio = suma/largo
    return promedio








lista = []
notas = int(input("cuantas notas desea ingresar?: "))
for i in range(notas):
    nota = float(input("ingrese las notas: "))
    lista.append(nota)
    print (lista)

promedio = calcular_promedio(lista)
print (f"el promedio es : {promedio}")

    





