"""
Programa que calcula el área de un rectángulo ingresando
el ancho y el alto, y determina si el área es mayor a 50 m².
"""
user_name = input("Ingrese su nombre: ")
rectangle_width = float(input("Ingrese el ancho del rectángulo en metros: "))
rectangle_height = float(input("Ingrese el alto del rectángulo en metros: "))
rectangle_area = rectangle_width * rectangle_height
is_large_area = rectangle_area > 50
print("\nResultados del cálculo:")
print("Usuario:", user_name)
print("Área del rectángulo:", rectangle_area, "m²")
if is_large_area:
    print("El área del rectángulo es mayor a 50 m².")
else:
    print("El área del rectángulo es menor o igual a 50 m².")
