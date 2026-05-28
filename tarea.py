# ============================================================
# PYTHON BASICS — guía rápida de referencia
# ============================================================
# Corre con: python3 python-basics.py
print("=== 1. VARIABLES Y TIPOS ===")
# Tipado dinámico — no declarás el tipo
nombre = "Max"           # str
edad = 30                # int
altura = 1.75            # float
es_dev = True            # bool
cosas = [1, 2, 3]        # list
datos = {"clave": "valor"}  # dict
# Type hint (opcional, ayuda al IDE)
saludo: str = "Hola"
print(f"{nombre=}, {edad=}, {altura=}, {es_dev=}")
# ============================================================
print("\n=== 2. STRINGS ===")
s = "Hola mundo"
print(s[0])           # H — indexación
print(s[0:4])         # Hola — slicing [inicio:fin]
print(s[::-1])        # odnum aloH — invertir
print(len(s))         # 10 — largo
print(s.upper())      # HOLA MUNDO
print(s.split())      # ['Hola', 'mundo']
print(", ".join(["a", "b", "c"]))  # a, b, c
print(f"El valor es {42}")  # f-strings
# ============================================================
print("\n=== 3. LISTAS ===")
nums = [3, 1, 4, 1, 5]
nums.append(9)        # [3, 1, 4, 1, 5, 9]
nums.sort()           # [1, 1, 3, 4, 5, 9]
print(nums)
print(nums[0], nums[-1])  # primero, último
print(len(nums))      # 6
# List comprehension (ESENCIAL)
pares = [x for x in range(10) if x % 2 == 0]
print(pares)          # [0, 2, 4, 6, 8]
# ============================================================
print("\n=== 4. TUPLAS Y SETS ===")
# Tupla — inmutable
punto = (10, 20)
x, y = punto         # unpacking
print(x, y)
# Set — sin duplicados, sin orden
unicos = {1, 2, 2, 3}
print(unicos)        # {1, 2, 3}
# ============================================================
print("\n=== 5. DICT ===")
user = {"name": "Max", "age": 30}
print(user["name"])           # Max
print(user.get("role", "N/A"))  # N/A — seguro
user["city"] = "Buenos Aires"
for k, v in user.items():
    print(f"  {k}: {v}")
# ============================================================
print("\n=== 6. CONDICIONALES ===")
edad = 18
if edad < 13:
    print("niño")
elif edad < 20:
    print("adolescente")
else:
    print("adulto")
# Ternario
msg = "mayor" if edad >= 18 else "menor"
# ============================================================
print("\n=== 7. BUCLES ===")
# for básico
for i in range(3):
    print(i, end=" ")  # 0 1 2
print()
# for con enumerate
frutas = ["manzana", "pera", "uva"]
for idx, fruta in enumerate(frutas):
    print(f"{idx}: {fruta}")
# while
n = 3
while n > 0:
    print(n, end=" ")
    n -= 1
print()
# ============================================================
print("\n=== 8. FUNCIONES ===")
def saludar(nombre: str, formal: bool = False) -> str:
    if formal:
        return f"Buenos días, {nombre}"
    return f"Hola {nombre}!"
print(saludar("Max"))
print(saludar("Max", formal=True))
# Args / kwargs
def suma(*args, **kwargs):
    print(f"args: {args}, kwargs: {kwargs}")
suma(1, 2, 3, x=10)
# Lambda (función anónima)
cuadrado = lambda x: x ** 2
print(cuadrado(5))  # 25
# ============================================================
print("\n=== 9. CLASES ===")
class Perro:
    # constructor
    def __init__(self, nombre: str, raza: str):
        self.nombre = nombre
        self.raza = raza
    def ladrar(self) -> str:
        return f"{self.nombre} dice Guau!"
    # representación legible
    def __str__(self) -> str:
        return f"{self.nombre} ({self.raza})"
milo = Perro("Milo", "Labrador")
print(milo)
print(milo.ladrar())
# Herencia
class PerroGuardian(Perro):
    def ladrar(self) -> str:
        return f"{self.nombre} dice GUAU GUAU!!!"
rex = PerroGuardian("Rex", "Pastor Alemán")
print(rex.ladrar())
# ============================================================
print("\n=== 10. EXCEPCIONES ===")
try:
    x = 1 / 0
except ZeroDivisionError:
    print("No se puede dividir por cero")
except Exception as e:
    print(f"Error inesperado: {e}")
else:
    print("Sin errores")
finally:
    print("Siempre se ejecuta")
# ============================================================
print("\n=== 11. ARCHIVOS ===")
with open("/tmp/ejemplo.txt", "w") as f:
    f.write("línea 1\nlínea 2\n")
with open("/tmp/ejemplo.txt", "r") as f:
    for linea in f:
        print(linea.strip())
# ============================================================
print("\n=== 12. MÓDULOS ===")
# Importar
import math
from datetime import datetime
print(math.sqrt(16))        # 4.0
print(datetime.now())       # fecha/hora actual
# ============================================================
print("\n=== 13. COMODINES ÚTILES ===")
# any() / all()
print(any([False, True, False]))  # True
print(all([True, True, False]))   # False
# zip()
nombres = ["Ana", "Luis", "Sol"]
edades = [25, 30, 22]
for n, e in zip(nombres, edades):
    print(f"{n}: {e}")
# sorted() con key
items = [("a", 3), ("b", 1), ("c", 2)]
ordenado = sorted(items, key=lambda x: x[1])
print(ordenado)  # [('b',1), ('c',2), ('a',3)]
# map() / filter()
nums = [1, 2, 3, 4]
print(list(map(lambda x: x*2, nums)))      # [2,4,6,8]
print(list(filter(lambda x: x > 2, nums))) # [3,4]
# ============================================================
print("\n=== 14. TIPS RÁPIDOS ===")
# Intercambiar variables
a, b = 1, 2
a, b = b, a
print(a, b)  # 2 1
# Unir listas
print([1, 2] + [3, 4])  # [1,2,3,4]
# * para desempaquetar
print(*[1, 2, 3])  # 1 2 3
# _ para valores que no te interesan
for _ in range(3):
    print("hola")
# == vs is
print(1 == 1)   # True — compara valor
print(1 is 1)   # True — compara identidad (cuidado)
# Enumerar con start
for i, v in enumerate("abc", start=1):
    print(i, v)
# ============================================================
print("\n=== TODOS LOS TESTS PASARON ===")