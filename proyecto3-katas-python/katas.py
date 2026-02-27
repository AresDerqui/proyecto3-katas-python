import math
from functools import reduce

# 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias de cada letra en la cadena. Los espacios no deben ser considerados.
def frecuencia_letras(cadena):
    frecuencias = {}
    for letra in cadena:
        if letra != " ": # Filtrado manual de espacios
            letra = letra.lower()
            # .get() permite evitar errores si la letra no existe aún en el dict
            frecuencias[letra] = frecuencias.get(letra, 0) + 1
    return frecuencias

# 2. Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map().
def doblar_valores(lista):
    return list(map(lambda x: x * 2, lista))

# 3. Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.
def buscar_palabra_objetivo(lista, objetivo):
    return [p for p in lista if objetivo in p]

# 4. Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map().
def diferencia_listas(l1, l2):
    # La función lambda toma un elemento de cada lista simultáneamente
    return list(map(lambda x, y: x - y, l1, l2))

# 5. Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5). La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado. Si es así, el estado será "aprobado"; de lo contrario, "suspenso". La función debe devolver una tupla que contenga la media y el estado.
def evaluar_media(numeros, nota_aprobado=5):
    if not numeros: return (0, "suspenso")
    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)

# 6. Escribe una función que calcule el factorial de un número de manera recursiva.
def factorial(n):
    if n < 0: return "Error: No existe factorial de negativos"
    if n == 0 or n == 1: # Caso base para detener la recursión
        return 1
    return n * factorial(n - 1)

# 7. Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map().
def tuplas_a_strings(lista_tuplas):
    # Usamos f-strings para convertir la tupla a texto rápidamente
    return list(map(lambda t: str(t), lista_tuplas))

# 8. Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de manera adecuada y muestra un mensaje indicando si la división fue exitosa o no.
def ejercicio_8_division():
    try:
        a = float(input("Introduce dividendo: "))
        b = float(input("Introduce divisor: "))
        print(f"Éxito: El resultado es {a / b}")
    except ValueError:
        print("Fallo: Debes introducir un número válido.")
    except ZeroDivisionError:
        print("Fallo: No se puede dividir por cero.")

# 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter().
def filtrar_mascotas(mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda m: m not in prohibidas, mascotas))

# 10. Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.
class ListaVaciaError(Exception): pass

def promedio_robusto(lista):
    try:
        if not lista:
            raise ListaVaciaError("La lista no puede estar vacía")
        return sum(lista) / len(lista)
    except ListaVaciaError as e:
        return f"Error controlado: {e}"

# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.
def ejercicio_11_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if not (0 <= edad <= 120):
            print("Error: Edad fuera de rango razonable.")
        else:
            print(f"Edad {edad} registrada correctamente.")
    except ValueError:
        print("Error: Debes introducir un número entero.")

# 12. Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra. Usa la función map().
def longitud_palabras(frase):
    return list(map(len, frase.split()))

# 13. Genera una función que, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas. Usa la función map().
def transformar_caracteres(caracteres):
    unicos = set(caracteres) # El set elimina los duplicados automáticamente
    return list(map(lambda c: (c.upper(), c.lower()), unicos))

# 14. Crea una función que retorne las palabras de una lista que comiencen con una letra en específico. Usa la función filter().
def filtrar_por_letra(lista, letra):
    return list(filter(lambda p: p.lower().startswith(letra.lower()), lista))

# 15. Crea una función lambda que sume 3 a cada número de una lista dada.
sumar_tres_lambda = lambda lista: list(map(lambda x: x + 3, lista))

# 16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter().
def filtrar_por_longitud(texto, n):
    return list(filter(lambda p: len(p) > n, texto.split()))

# 17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número 572. Usa la función reduce().
def digitos_a_numero(digitos):
    # Convertimos cada número a string, los pegamos y volvemos a int
    return int(reduce(lambda x, y: str(x) + str(y), digitos))

# 18. Escribe un programa en Python que cree una lista de diccionarios con información de estudiantes (nombre, edad, calificación) y use filter para extraer a los estudiantes con una calificación mayor o igual a 90.
def estudiantes_excelentes(estudiantes):
    return list(filter(lambda e: e['calificacion'] >= 90, estudiantes))

# 19. Crea una función lambda que filtre los números impares de una lista dada.
filtrar_impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))

# 20. Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int. Usa la función filter().
def extraer_enteros(lista):
    return list(filter(lambda x: isinstance(x, int), lista))

# 21. Crea una función que calcule el cubo de un número dado mediante una función lambda.
cubo_lambda = lambda n: n ** 3

# 22. Dada una lista numérica, obtén el producto total de los valores. Usa la función reduce().
def producto_total(lista):
    return reduce(lambda x, y: x * y, lista)

# 23. Concatena una lista de palabras. Usa la función reduce().
def concatenar_lista(lista):
    return reduce(lambda x, y: x + " " + y, lista)

# 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce().
def diferencia_total_reduce(lista):
    return reduce(lambda x, y: x - y, lista)

# 25. Crea una función que cuente el número de caracteres en una cadena de texto dada.
def contar_caracteres(texto):
    return len(texto)

# 26. Crea una función lambda que calcule el resto de la división entre dos números dados.
resto_lambda = lambda a, b: a % b

# 27. Crea una función que calcule el promedio de una lista de números.
def promedio_simple(lista):
    return sum(lista) / len(lista) if lista else 0

# 28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.
def buscar_duplicado(lista):
    vistos = set()
    for x in lista:
        if x in vistos: return x
        vistos.add(x)
    return None

# 29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.
def enmascarar_datos(valor):
    s = str(valor)
    if len(s) <= 4: return s
    return "#" * (len(s) - 4) + s[-4:]

# 30. Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras pero en diferente orden.
def es_anagrama(p1, p2):
    return sorted(p1.lower()) == sorted(p2.lower())

# 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista. Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción.
def buscar_nombre_con_error():
    nombres = input("Nombres (separados por comas): ").split(",")
    nombres = [n.strip() for n in nombres]
    buscar = input("Nombre a buscar: ").strip()
    if buscar in nombres:
        print(f"{buscar} encontrado.")
    else:
        raise ValueError(f"El nombre {buscar} no se encuentra en la lista.")

# 32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.
def buscar_empleado(nombre, empleados):
    # empleados es una lista de dicts: [{'nombre': '...', 'puesto': '...'}]
    for emp in empleados:
        if emp['nombre'] == nombre:
            return emp['puesto']
    return "La persona no trabaja aquí"

# 33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.
sumar_listas_lambda = lambda l1, l2: list(map(lambda x, y: x + y, l1, l2))

# 34. Crea la clase Arbol... (Sigue las instrucciones del enunciado)
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [r + 1 for r in self.ramas]

    def quitar_rama(self, pos):
        if 0 <= pos < len(self.ramas):
            self.ramas.pop(pos)

    def info_arbol(self):
        return f"Tronco: {self.tronco}, Ramas: {len(self.ramas)}, Longitudes: {self.ramas}"

# 35. Crea la clase UsuarioBanco... (Sigue las instrucciones del enunciado)
class UsuarioBanco:
    def __init__(self, nombre, saldo, tiene_cuenta):
        self.nombre = nombre
        self.saldo = saldo
        self.tiene_cuenta = tiene_cuenta

    def agregar_dinero(self, monto):
        self.saldo += monto

    def retirar_dinero(self, monto):
        if monto > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= monto

    def transferir_dinero(self, otro_usuario, monto):
        # Para transferir, primero intentamos retirar del emisor (self)
        self.retirar_dinero(monto)
        otro_usuario.agregar_dinero(monto)

# 36. Crea una función llamada procesar_texto... (Sigue las instrucciones del enunciado)
def procesar_texto(texto, opcion, *args):
    def contar(t):
        palabras = t.split()
        return {p: palabras.count(p) for p in set(palabras)}
    
    def reemplazar(t, vieja, nueva):
        return t.replace(vieja, nueva)
    
    def eliminar(t, palabra):
        return t.replace(palabra, "").replace("  ", " ").strip()

    if opcion == "contar": return contar(texto)
    elif opcion == "reemplazar": return reemplazar(texto, args[0], args[1])
    elif opcion == "eliminar": return eliminar(texto, args[0])

# 37. Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario.
def que_hora_es(hora):
    if 6 <= hora < 12: return "Es de día (mañana)"
    elif 12 <= hora < 20: return "Es de tarde"
    else: return "Es de noche"

# 38. Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica.
def calificacion_texto(nota):
    if 0 <= nota <= 69: return "insuficiente"
    elif 70 <= nota <= 79: return "bien"
    elif 80 <= nota <= 89: return "muy bien"
    elif 90 <= nota <= 100: return "excelente"

# 39. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura).
def calcular_area(figura, datos):
    if figura == "rectangulo": return datos[0] * datos[1]
    elif figura == "triangulo": return (datos[0] * datos[1]) / 2
    elif figura == "circulo": return math.pi * (datos[0] ** 2)

# 40. Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra...
def calcular_compra_final():
    precio = float(input("Precio original: "))
    tiene_cupon = input("¿Tienes cupón? (si/no): ").lower()
    if tiene_cupon == "si":
        descuento = float(input("Valor del cupón: "))
        if descuento > 0:
            precio -= descuento
    print(f"Precio final: {max(0, precio)}")