def solicita_y_valida_numero():  
       while True:
            try:
             numero = int(input("ingrese un numero: "))
             break
            except ValueError:
             print("ingrese un numero correcto")
       return numero

numero = solicita_y_valida_numero()

if numero > 0:
  print("es positivo")
elif numero < 0:
  print("es negativo")
else:
  print("es 0")
