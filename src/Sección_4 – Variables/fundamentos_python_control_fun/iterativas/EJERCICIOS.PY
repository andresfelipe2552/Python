
# 1. Recorrer una lista con for
frutas = ["manzana", "banana", "cereza"]
for fruta in frutas:
    print(fruta)

print("\n")

# 2. Usar range()
for i in range(5):
    print(i)

print("\n")

# 3. Suma de los primeros 10 números
suma = 0
for i in range(1, 11):
    suma += i
print("Suma:", suma)

print("\n")

# 4. Mostrar solo números pares
for i in range(10):
    if i % 2 == 0:
        print(i)

print("\n")

# 5. Enumerate
nombres = ["Ana", "Carlos", "Elena"]
for i, nombre in enumerate(nombres):
    print(i, nombre)

print("\n")

# 6. Recorrer cadena
texto = "Python"
for letra in texto:
    print(letra)

print("\n")

# 7. Diccionario
usuario = {"nombre": "Laura", "edad": 28}
for clave, valor in usuario.items():
    print(clave, valor)

print("\n")

# 8. List comprehension
cuadrados = [x**2 for x in range(5)]
print(cuadrados)

pares = [x for x in range(10) if x % 2 == 0]
print(pares)

print("\n")

# 9. Bucles anidados
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end=" ")
    print()

print("\n")

# 10. While básico
contador = 1
while contador <= 5:
    print(contador)
    contador += 1

print("\n")

# 11. While con condición
x = 0
while x < 3:
    print("x =", x)
    x += 1

print("\n")

# 12. Break
for i in range(10):
    if i == 5:
        break
    print(i)

print("\n")

# 13. Continue
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)

print("\n")

# 14. Pass
for i in range(5):
    if i < 2:
        pass
    else:
        print("i =", i)

print("\n")

# 15. Else en bucle
for i in range(5):
    if i == 10:
        break
else:
    print("Bucle terminado sin break")