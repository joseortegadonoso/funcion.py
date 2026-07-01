inventario = {}


cantidad = int(input("ingrese la cantidad de productos: "))


for i  in range(cantidad):
    producto = input("ingrese el producto: ")
    stock = int(input("ingrese la cantidad del producto: "))


    inventario [producto] = stock


producto = input("ingrese el producto a modificar:  ")
stock = int(input("ingrese la cantidad: "))


if producto in inventario.keys():
    inventario[producto] = stock
    print ("inventario actualizado ")
    print (inventario)
else:
    print(f"la llave {producto} no se encuentra registrada")
