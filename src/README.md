## Escenario

El comando **`print()`**, el cual es una de las directivas más sencillas de Python, simplemente imprime una línea de texto en la pantalla.

En tu primer laboratorio:

- Utiliza la función **`print()`** para imprimir la linea **`¡Hola, Mundo!`** en la pantalla. Usa comillas dobles alrededor de la cadena.
damentos_python/src/puntaje_final_jugador.py
¡Hola, Mundo!

- Habiendo hecho eso, usa la función **`print()`** nuevamente, pero esta vez imprime tu nombre.
print ("ANDRES PORTILLO")
PS C:\Users\Sena\Desktop\fundamentos_python> & "C:\Program Files\Python314\python.exe" c:/Users/Sena/Desktop/fundamentos_python/src/puntaje_final_jugador.py
ANDRES PORTILLO
- Elimina las comillas dobles y ejecuta tu código. Mira la reacción de Python. ¿Qué tipo de error arroja?
File "c:\Users\Sena\Desktop\fundamentos_python\src\puntaje_final_jugador.py", line 1
    print (ANDRES PORTILLO)
    ERROR DE SINTAXIS 
- Luego, elimina los paréntesis, vuelve a colocar las comillas dobles y ejecuta tu código nuevamente. ¿Qué tipo de error arroja esta vez?
 PS C:\Users\Sena\Desktop\fundamentos_python> & "C:\Program Files\Python314\python.exe" c:/Users/Sena/Desktop/fundamentos_python/src/puntaje_final_jugador.py
  File "c:\Users\Sena\Desktop\fundamentos_python\src\puntaje_final_jugador.py", line 1
    print "ANDRES PORTILLO"
    ^^^^^^^^^^^^^^^^^^^^^^^
   ERROR DE SINTAXIS
- Experimenta todo lo que puedas. Cambia las comillas dobles a comillas simples, usa múltiples funciones **`print()`** en la misma línea, y luego en diferentes líneas. Mira qué pasa.

PS C:\Users\Sena\Desktop\fundamentos_python> & "C:\Program Files\Python314\python.exe" c:/Users/Sena/Desktop/fundamentos_python/src/puntaje_final_jugador.py
  File "c:\Users\Sena\Desktop\fundamentos_python\src\puntaje_final_jugador.py", line 1
    print 'ANDRES PORTILLO'
    ERROR DE SINTAXIS

# **LAB  La función print() y sus argumentos**

## Escenario

Modifica la primera línea de código en el editor, usando las palabras claves reservadas sep y end, para que se obtenga la salida esperada. Emplea dos funciones print() en el editor.

No cambies nada en la segunda invocación del print().
[text](<LAB _La_función print()_y_sus_argumentos.PY>)
Programming***Essentials***in...Python

# **LAB  Dando formato a la salida**

## Escenario

Te recomendamos encarecidamente que **juegues con el código** que hemos escrito para y realiza algunos (quizás incluso destructivos) cambios. Siéntete libre de modificar cualquier parte del código, pero hay una condición - aprende de tus errores y saca tus propias conclusiones.

Intenta:

- minimizar el número de invocaciones de la función **`print()`** insertando **`\n`** en las cadenas;
![alt text](image-1.png)
- hacer que la flecha sea el doble de grande (pero mantener las proporciones)
![alt text](image.png)

- duplica la flecha, colocando ambas flechas una al lado de la otra; nota: una cadena se puede multiplicar usando el siguiente truco: **`"string" * 2`** producirá **`"stringstring"`** (pronto contaremos más al respecto)
![alt text](image-2.png)
- elimina cualquiera de las comillas y observe detenidamente la respuesta de Python; presta atención a dónde Python ve un error - ¿es este el lugar donde realmente existe el error?
Me muestra la linea pero la ubicacion no es direcamente la de la comilla
![alt text](image-3.png)
- haz lo mismo con algunos de los paréntesis;
PS C:\Users\Sena\Desktop\fundamentos_python> & "C:\Program Files\Python314\python.exe" c:/Users/Sena/Desktop/fundamentos_python/src/LAB_Dando_formato_a_la_salida.py
  File "c:\Users\Sena\Desktop\fundamentos_python\src\LAB_Dando_formato_a_la_salida.py", line 5
    print"***   ***"
    ^^^^^^^^^^^^^^^^
- cambia cualquiera de las palabras **`print`** por otra cosa, que difiera solo en mayúsculas y minúsculas (por ejemplo, **`Print`**) - qué sucede ahora?
 File "c:\Users\Sena\Desktop\fundamentos_python\src\LAB_Dando_formato_a_la_salida.py", line 5
    print"***   ***"
    ^^^^^^^^^^^^^^^^
- reemplaza algunas de las comillas con apóstrofes; observa lo que sucede con cuidado.
![alt text](image-4.png)

# **LAB  Literales de Python - Cadenas**

## Escenario

Escriba un fragmento de código de una línea, utilizando la función print(), así como los caracteres de nuevalínea y de escape, para que coincida con el resultado esperado que se muestra en la salida.
![alt text](image-5.png)