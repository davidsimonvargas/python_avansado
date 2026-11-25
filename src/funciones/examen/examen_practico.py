## 1. Funciones Básicas Crea una función llamada calcular_area_rectangulo que reciba la base y la altura de un rectángulo 
# (números enteros o flotantes) y retorne su área calculada. Pruébala llamándola con dos valores distintos e imprime el resultado.

def calcular_area_rectangulo(base, altura):
    return base * altura

base = float(input("Escribe la base: "))
altura = float(input("Escribe la altura: "))

area = calcular_area_rectangulo(base, altura)

print("El área calculada es:", area)
## 2. Parámetros Nominales y por Defecto Crea una función llamada calcular_precio_final que calcule el precio de un producto aplicando 
# un impuesto y un descuento opcional. ● Parámetros por defecto: impuesto = 0.18 (18%) y descuento = 0.0. ● Utiliza argumentos nominales
#  en su llamada para aplicar solo un descuento del 0.05 (5%) manteniendo el impuesto por defecto.

def calcular_precio_final(precio, impuesto=0.18, descuento=0.0):
    total = precio + (precio * impuesto)
    total = total - (total * descuento)
    return total

precio = float(input("Escribe el precio del producto: "))

resultado = calcular_precio_final(precio, descuento=0.05)

print("El precio después del impuesto y descuento es:", resultado)


#  3. Type-hints (Anotaciones de tipo) Diseña una función llamada obtener_promedio que reciba una lista de números enteros (list[int]) 
# y retorne un número flotante (float) que represente el promedio de los valores. Incluye las anotaciones de tipo estrictas vistas en el 
# apunte. 

def obtener_promedio(datos: list[int]) -> float:
    total = sum(datos)
    promedio = total / len(datos)
    return promedio

datos = []

cantidad = int(input("Ingresa la cantidad de números: "))

for i in range(cantidad):
    valor = int(input("Escribe un número: "))
    datos.append(valor)

resultado = obtener_promedio(datos)

print("El promedio calculado es:", resultado)

# 4. Empaquetado Posicional (*args) Crea una función llamada unir_frases(*args) que reciba una cantidad variable de cadenas de texto (str)
#  y las una en una sola oración separadas por un espacio, retornando el resultado final. 

def unir_frases(*args: str) -> str:
    frase_completa = ""

    for palabra in args:
        frase_completa += palabra + " "

    return frase_completa.strip()

texto1 = input("Escribe la primera frase: ")
texto2 = input("Escribe la segunda frase: ")
texto3 = input("Escribe la tercera frase: ")

resultado = unir_frases(texto1, texto2, texto3)

print("Texto unido:", resultado)


# 5. Empaquetado Nominal (**kwargs) Diseña una función llamada generar_perfil_usuario(**kwargs) que reciba datos arbitrarios en formato 
# clave-valor (como nombre, edad, país, profesión) y devuelva una cadena de texto descriptiva que recorra el diccionario armado e imprima
#  cada característica del usuario. 

def generar_perfil_usuario(**kwargs) -> str:
    informacion = "Datos del usuario:\n"

    for dato in kwargs:
        informacion += dato + ": " + str(kwargs[dato]) + "\n"

    return informacion

nombre = input("Escribe tu nombre: ")
edad = input("Escribe tu edad: ")
pais = input("Escribe tu país: ")
profesion = input("Escribe tu profesión: ")

perfil = generar_perfil_usuario(
    nombre=nombre,
    edad=edad,
    pais=pais,
    profesion=profesion
)

print(perfil)


# 6. Funciones Anónimas (lambda) Crea una función anónima (lambda) asignada a una variable llamada es_par que reciba un número entero 
# y devuelva True si es par y False en caso contrario. Pruébala pasando un número par y uno impar.

es_par = lambda n: n % 2 == 0

numero1 = int(input("Escribe un número par: "))
numero2 = int(input("Escribe un número impar: "))

print("Primer número:", es_par(numero1))
print("Segundo número:", es_par(numero2))



#  7. Documentación (docstring) Crea una función llamada calcular_potencia(base: float, exponente: float) -> float que eleve un número a
#  su potencia. Añade un docstring completo que cumpla estrictamente con la advertencia del apunte: 1. Breve explicación. 
# 2. Especificación y tipos de los parámetros. 3. Restricciones (ej. el exponente no debe ser negativo). 
# 4. Características del valor que retorna.

def calcular_potencia(base: float, exponente: float) -> float:
    """
    Calcula la potencia de un número utilizando un exponente.

    Parámetros:
        base (float): Número inicial que se elevará.
        exponente (float): Número que indica la potencia.

    Restricciones:
        El exponente no puede ser negativo.

    Retorna:
        float: Valor resultante de la operación de potencia.
    """
    if exponente < 0:
        raise ValueError("No se permite un exponente negativo.")

    return float(base ** exponente)

base = float(input("Escribe el número base: "))
exponente = float(input("Escribe la potencia: "))

potencia = calcular_potencia(base, exponente)

print("El valor de la potencia es:", potencia)


#  8. Closure (Clausura) Escribe una función externa llamada crear_validador_limite(limite_maximo: int) que retorne una función interior.
#  Esta función interior debe recibir un número y retornar True si es menor o igual al limite_maximo, o False si lo supera. Pon a prueba
#  tu closure creando un validador con límite 100.

def crear_validador_limite(limite_maximo: int):
    def comprobar(numero: int) -> bool:
        return numero <= limite_maximo

    return comprobar

limite = 100

validar = crear_validador_limite(limite)

numero = int(input("Escribe el número a comprobar: "))

resultado = validar(numero)

print("Resultado de la validación:", resultado)


# 9. Programación Funcional (map()) Dada una lista de precios en dólares: precios: list[float] = [10.5, 20.0, 50.0, 5.99], utiliza la 
# función integrada map() combinada con una función lambda para incrementar todos los precios en un 10% (multiplicarlos por 1.10).
#  Recuerda envolver el resultado en list() para visualizarlo. 

precios: list[float] = [10.5, 20.0, 50.0, 5.99]

def aumentar(precio):
    return precio * 1.10

resultado = list(map(lambda x: aumentar(x), precios))

print("Lista de precios:", precios)
print("Lista con aumento:", resultado)
# 10. Programación Funcional (filter()) Dada una lista de palabras: palabras: list[str] = ["sol", "computadora", "luz", "programacion", 
# "ia", "python"], utiliza la función integrada filter() y una función lambda para filtrar y quedarte únicamente con aquellas palabras 
# que tengan más de 4 caracteres. Muestra el resultado convertido en lista. 

# Lista de palabras
palabras: list[str] = [
    "sol", "computadora", "luz",
    "programacion", "ia", "python"
]

resultado = list(filter(lambda x: len(x) > 4, palabras))

print("Lista inicial:", palabras)
print("Palabras filtradas:", resultado) 