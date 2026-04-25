# =========================
# 1. Función básica
# =========================
def saludar():
    print("¡Hola, mundo!")

saludar()


# =========================
# 2. Función con parámetro
# =========================
def saludar_persona(nombre):
    print(f"Hola, {nombre}")

saludar_persona("Ana")


# =========================
# 3. Función con return
# =========================
def cuadrado(x):
    return x * x

print("Cuadrado:", cuadrado(4))


# =========================
# 4. Función con varios parámetros
# =========================
def calcular_area_rectangulo(base, altura):
    return base * altura

print("Área rectángulo:", calcular_area_rectangulo(5, 3))


# =========================
# 5. Función con valor por defecto
# =========================
def saludar(nombre, mensaje="Hola"):
    print(f"{mensaje}, {nombre}")

saludar("Carlos")
saludar("María", "¿Cómo estás?")


# =========================
# 6. Función booleana
# =========================
def es_par(numero):
    return numero % 2 == 0

print("¿Es par?", es_par(10))
print("¿Es par?", es_par(7))


# =========================
# 7. Conversión de temperatura
# =========================
def celsius_a_fahrenheit(c):
    return (c * 9/5) + 32

print("25°C =", celsius_a_fahrenheit(25), "°F")


# =========================
# 8. Return anticipado
# =========================
def dividir(a, b):
    if b == 0:
        return "Error: división por cero"
    return a / b

print(dividir(10, 2))
print(dividir(10, 0))


# =========================
# 9. Múltiples retornos
# =========================
def estadisticas(numeros):
    total = sum(numeros)
    promedio = total / len(numeros)
    minimo = min(numeros)
    maximo = max(numeros)
    return total, promedio, minimo, maximo

datos = [4, 8, 15, 16, 23, 42]
suma, media, menor, mayor = estadisticas(datos)

print("Suma:", suma)
print("Media:", media)
print("Min:", menor)
print("Max:", mayor)


# =========================
# 10. *args (varios argumentos)
# =========================
def sumar(*numeros):
    return sum(numeros)

print("Suma múltiple:", sumar(1, 2, 3, 4, 5))


# =========================
# 11. **kwargs (argumentos con nombre)
# =========================
def mostrar_datos(**datos):
    for clave, valor in datos.items():
        print(clave, ":", valor)

mostrar_datos(nombre="Python", tipo="Lenguaje", año=1991)


# =========================
# 12. Función con lista
# =========================
def crear_lista_pares(maximo):
    return [n for n in range(2, maximo + 1, 2)]

print("Pares:", crear_lista_pares(10))


# =========================
# 13. Diccionario con función
# =========================
def cuadrados(lista):
    return {n: n**2 for n in lista}

print("Cuadrados:", cuadrados([1, 2, 3, 4]))


# =========================
# 14. Validación de datos
# =========================
def calcular_descuento(precio, porcentaje):
    if precio < 0 or porcentaje < 0 or porcentaje > 100:
        return "Error en los datos"

    return precio - (precio * porcentaje / 100)

print("Descuento:", calcular_descuento(100, 15))


# =========================
# 15. Función final combinada
# =========================
def formatear_texto(texto, mayus=False, prefijo="", sufijo=""):
    if mayus:
        texto = texto.upper()

    palabras = texto.split()
    resultado = [f"{prefijo}{p}{sufijo}" for p in palabras]

    return " ".join(resultado)

print(formatear_texto("python es genial"))
print(formatear_texto("python es genial", mayus=True, prefijo="#", sufijo="!"))