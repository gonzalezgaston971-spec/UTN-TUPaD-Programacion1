#Ejercicio 1— “Caja del Kiosco”

total_con_descuento = 0
total_sin_descuento = 0
ahorro_total = 0

while True:
    nombre_cliente = input("Ingrese su nombre: ").strip()
    if nombre_cliente != "" and nombre_cliente.replace(" ", "").isalpha():
        break
    print("ERROR: el nombre no puede estar vacío o contener números")

while True:
    cantidad_productos = input("Ingrese la cantidad de productos: ").strip()
    if cantidad_productos.isdigit() and int(cantidad_productos) > 0:
        cantidad_productos = int(cantidad_productos)
        break
    print("ERROR: solo se permiten enteros positivos")

for i in range(cantidad_productos):
    while True:
        precio_prod = input(f"indique el precio del producto {i + 1}:").strip()
        if precio_prod != "" and precio_prod.isdigit() and int(precio_prod) > 0:
            print("ingresado")
            precio_prod=int(precio_prod)
            break
        else:
            print("ERROR")
    
    total_sin_descuento+=precio_prod

    while True:
        tiene_descuento = input("tiene descuento(s/n):").lower().strip()
        if tiene_descuento != "" and tiene_descuento in ("s","n"):
            if tiene_descuento == "s":
                descuento=precio_prod*0.10
                precio_con_descuento = precio_prod-descuento
                total_con_descuento+=precio_con_descuento
                ahorro_total+=descuento
                break
            else:
                total_con_descuento+=precio_prod
                ahorro_total+=0
                break
        else:
            print("ERROR:ingrese s o n")
    
    producto= i + 1 
    con_desceunto=tiene_descuento

promedio_productos = total_con_descuento/cantidad_productos

print(f"cliente:{nombre_cliente}")
print(f"cantidad de productos:{cantidad_productos}")
print(f"total sin descuento ${total_sin_descuento}")
print(f"total con descuento ${total_con_descuento}")
print(f"total ahorrado ${ahorro_total}")
print(f"promedio de precio ${promedio_productos:.2f}")
