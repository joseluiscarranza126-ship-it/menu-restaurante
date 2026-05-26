#jose carranza 
#problema 2

#menu del restaurante
menu =[
    ["hamburguesa", "comida rapida", 15000],
    ["pizza", "comida rapida", 20000],
    ["ensalada", "comida saludable", 12000],
    ["jugo natural", "bebida saludable", 8000],
    ["cafe", "bebida caliente", 5000],
    ["postre","dulce", 7000]
]



#entrada del usuario
categoria_objetivo = input("ingrese la categoria objetivo:").lower()
umbral_precio = float(input("ingrese el umbral de precio:"))
descuento = 0.15

#funcion para calcular precio final
def calcular_precio_final( producto):
    nombre, categoria,precio_base=producto
    
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base

    return precio_final

#mostrar resultados

print("menu de promocion\n")
for producto in menu:
    nombre, categoria, precio_base = producto
    precio_final = calcular_precio_final( producto)
    print(f"producto:{nombre}")
    print(f"categoria:{categoria}")
    print(f"precio base:${precio_base}")
    print(f"precio final:${precio_final:.2f}")
    print("-----------------------------")