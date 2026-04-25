
# 1
edad = int(input("Edad: "))
print("Mayor" if edad >= 18 else "Menor")

# 2
n = float(input("Número: "))
if n > 0:
    print("Positivo")
elif n < 0:
    print("Negativo")
else:
    print("Cero")

# 3
n = int(input("Número: "))
print("Par" if n % 2 == 0 else "Impar")

# 4
clave = input("Clave: ")
print("OK" if clave == "1234" else "Error")

# 5
a = int(input("A: "))
b = int(input("B: "))
print(a if a > b else b)

# 6
nota = float(input("Nota: "))
print("Aprobado" if nota >= 3 else "Reprobado")

# 7
edad = int(input("Edad: "))
if edad < 13:
    print("Niño")
elif edad < 18:
    print("Adolescente")
elif edad < 60:
    print("Adulto")
else:
    print("Mayor")

# 8
nota = int(input("Nota: "))
if nota >= 90:
    print("Excelente")
elif nota >= 80:
    print("Bueno")
elif nota >= 70:
    print("Regular")
else:
    print("Bajo")

# 9
dia = int(input("Día 1-7: "))
dias = ["Lun","Mar","Mie","Jue","Vie","Sab","Dom"]
print(dias[dia-1] if 1 <= dia <= 7 else "Error")

# 10
edad = int(input("Edad: "))
inv = input("Inv (si/no): ")
print("Entra" if edad >= 18 and inv == "si" else "No entra")

# 11
compra = float(input("Compra: "))
vip = input("VIP si/no: ")
print("Descuento" if compra > 100 or vip == "si" else "Sin descuento")

# 12
sol = input("Sol si/no: ")
lluvia = input("Lluvia si/no: ")
print("Salir" if sol == "si" and lluvia == "no" else "Casa")

# 13
a = float(input("A: "))
b = float(input("B: "))
op = input("+ - * /: ")

if op == "+":
    print(a+b)
elif op == "-":
    print(a-b)
elif op == "*":
    print(a*b)
elif op == "/":
    print(a/b)
else:
    print("Error")

# 14
anio = int(input("Año: "))
print("Bisiesto" if (anio%4==0 and anio%100!=0) or (anio%400==0) else "No")

# 15
u = input("User: ")
c = input("Pass: ")
print("OK" if u=="admin" and c=="1234" else "NO")