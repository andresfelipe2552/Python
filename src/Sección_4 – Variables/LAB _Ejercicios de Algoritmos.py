# 1. Puntaje total
p1 = float(input("Puntos nivel 1: "))
p2 = float(input("Puntos nivel 2: "))
p3 = float(input("Puntos nivel 3: "))
total_puntos = p1 + p2 + p3
print("Puntaje total:", total_puntos)


# 2. Tiempo total en segundos
h = float(input("Horas: "))
m = float(input("Minutos: "))
s = float(input("Segundos: "))
total_segundos = h * 3600 + m * 60 + s
print("Tiempo total en segundos:", total_segundos)


# 3. Daño total
d1 = float(input("Daño ataque 1: "))
d2 = float(input("Daño ataque 2: "))
d3 = float(input("Daño ataque 3: "))
print("Daño total:", d1 + d2 + d3)


# 4. Experiencia total
e1 = float(input("Exp misión 1: "))
e2 = float(input("Exp misión 2: "))
e3 = float(input("Exp misión 3: "))
print("Experiencia total:", e1 + e2 + e3)


# 5. Porcentaje de vida
vida_max = float(input("Vida máxima: "))
vida_act = float(input("Vida actual: "))
porcentaje_vida = (vida_act / vida_max) * 100
print("Vida restante:", porcentaje_vida, "%")


# 6. Oro total
o1 = float(input("Oro misión 1: "))
o2 = float(input("Oro misión 2: "))
o3 = float(input("Oro misión 3: "))
print("Oro total:", o1 + o2 + o3)


# 7. Velocidad promedio
distancia = float(input("Distancia: "))
tiempo = float(input("Tiempo: "))
velocidad = distancia / tiempo
print("Velocidad promedio:", velocidad)


# 8. Costo total mejoras
c1 = float(input("Mejora 1: "))
c2 = float(input("Mejora 2: "))
c3 = float(input("Mejora 3: "))
print("Costo total:", c1 + c2 + c3)


# 9. Tiempo restante misión
total = float(input("Tiempo total misión: "))
transcurrido = float(input("Tiempo transcurrido: "))
print("Tiempo restante:", total - transcurrido)


# 10. Nivel promedio equipo
n1 = float(input("Nivel jugador 1: "))
n2 = float(input("Nivel jugador 2: "))
n3 = float(input("Nivel jugador 3: "))
print("Nivel promedio:", (n1 + n2 + n3) / 3)


# 11. Daño crítico
base = float(input("Daño base: "))
multi = float(input("Multiplicador crítico: "))
print("Daño crítico:", base * multi)


# 12. Minutos a horas y minutos
minutos = float(input("Minutos totales: "))
horas = minutos // 60
resto = minutos % 60
print("Horas:", horas, "Minutos:", resto)


# 13. Porcentaje misiones
total_m = float(input("Total misiones: "))
completadas = float(input("Misiones completadas: "))
print("Porcentaje:", (completadas / total_m) * 100, "%")


# 14. Costo objetos
o1 = float(input("Objeto 1: "))
o2 = float(input("Objeto 2: "))
o3 = float(input("Objeto 3: "))
print("Costo total:", o1 + o2 + o3)


# 15. Tiempo promedio partidas
t1 = float(input("Partida 1: "))
t2 = float(input("Partida 2: "))
t3 = float(input("Partida 3: "))
print("Promedio:", (t1 + t2 + t3) / 3)


# 16. Porcentaje enemigos derrotados
total_e = float(input("Total enemigos: "))
derrotados = float(input("Enemigos derrotados: "))
print("Porcentaje:", (derrotados / total_e) * 100, "%")