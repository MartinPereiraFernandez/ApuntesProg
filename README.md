# Apuntes de Programación (Python) – Recu

Chuleta basada en los exámenes de clase (equipos/aulas, torneos, xogadores, asientos, barcos).
Todos siguen la misma plantilla: **clase con validación → clase con lista de objetos → excepción → importación de fichero → menú**.

> **Regla de oro:** usa los nombres EXACTOS del enunciado (`get_nome`, `add_equipo`, `eliminar_equipo`...). Aquí los ejemplos van con esos nombres.

---

## 0. Checklist antes de entregar

- [ ] Atributos privados (`self.__x`) y **sin setter** si dice "non modificable".
- [ ] Cada clase en su archivo; pruebas dentro de `if __name__ == "__main__":`.
- [ ] Nombres de métodos y formatos de `__str__` copiados del enunciado.
- [ ] Comprobar **antes** de añadir (`-1` duplicado, `-2` lleno).
- [ ] `return` dentro del `if` al encontrar algo en un bucle; el `raise` / `return -1` **fuera** del `for`.
- [ ] `get_...` devuelve `None` si no existe; la **excepción** la lanza quien usa ese `None`.
- [ ] `try/except` en todos los `int(input(...))` y en las llamadas que lanzan excepciones.
- [ ] El menú avisa siempre del resultado y **no se cierra nunca** por un error.
- [ ] Probar cada método con un `print` antes de pasar al siguiente.

---

## 1. Clase y objetos

```python
class Xogador:
    def __init__(self, nome: str):
        self.__nome = nome          # llega por parámetro
        self.__puntuacion = 0       # valor inicial fijo

    def get_nome(self) -> str:
        return self.__nome          # SIN paréntesis: es un atributo

    def get_puntuacion(self) -> int:
        return self.__puntuacion

    def set_puntos(self, p: int) -> None:
        self.__puntuacion += p      # modifica, no devuelve nada

    def __str__(self) -> str:
        return f"{self.__nome} - Puntos: {self.__puntuacion}"   # DEVUELVE, no imprime
```

- `self` = el objeto con el que trabajas. Dentro de la clase: `self.__x`. Fuera: `objeto.metodo()`.
- Si el enunciado dice "incrementa en 1" (`add_victoria`), **no recibe parámetros**: `self.__ganhados += 1`.
- **Calcular no es guardar:** `get_puntos` hace `return self.__ganhados * 3 + self.__empates`, sin crear atributos nuevos.
- Imprimir una lista de objetos **no** usa `__str__`: recorre con `for x in lista: print(x)`.

### No modificable
El atributo se asigna solo en `__init__` y **no se escribe setter**. Solo getter.

---

## 2. Estado validado + ValueError

```python
class Equipo:
    ESTADOS = ("operativo", "avariado", "mantemento")    # tupla: no cambia

    def __init__(self, codigo, procesador, ram, disco):
        self.__codigo = codigo
        self.__procesador = procesador
        self.__ram = ram
        self.__disco = disco
        self.__estado = "operativo"        # NO se recibe por parámetro

    def set_estado(self, estado):
        if estado not in Equipo.ESTADOS:
            raise ValueError("Estado inválido")
        self.__estado = estado
```

Con propiedades (si el profesor las pide):

```python
    @property
    def estado(self):
        return self.__estado

    @estado.setter
    def estado(self, valor):
        if not isinstance(valor, str) or valor not in Equipo.ESTADOS:
            raise ValueError("Estado inválido")
        self.__estado = valor
# uso: e.estado = "avariado"     print(e.estado)
```

---

## 3. Excepción propia

Archivo `equipoNonExisteError.py`:

```python
class EquipoNonExisteError(Exception):    # ¡hereda de Exception!
    pass
```

Lanzar y capturar:

```python
from equipoNonExisteError import EquipoNonExisteError

raise EquipoNonExisteError("O equipo non existe")

try:
    aula.cambiar_estado_equipo("PC1", "avariado")
except EquipoNonExisteError as e:
    print(e)
except ValueError as e:
    print(e)
```

---

## 4. Clase con lista de objetos

```python
class Aula:
    def __init__(self, nome, num_max_equipos):
        self.__nome = nome
        self.__equipos = []                    # vacía, no se recibe
        self.__num_max_equipos = num_max_equipos

    def numero_equipos(self):
        return len(self.__equipos)

    def get_equipo(self, codigo):
        for e in self.__equipos:
            if e.get_codigo() == codigo:
                return e
        return None                            # FUERA del for

    def add_equipo(self, equipo):
        for e in self.__equipos:
            if e.get_codigo() == equipo.get_codigo():   # compara CÓDIGO, no objetos
                return -1
        if len(self.__equipos) >= self.__num_max_equipos:   # >=
            return -2
        self.__equipos.append(equipo)          # append, no __add__
        return len(self.__equipos) - 1         # posición

    def eliminar_equipo(self, codigo):
        for e in self.__equipos:
            if e.get_codigo() == codigo:
                self.__equipos.remove(e)
                return True                    # sale justo después de borrar
        return False

    def cambiar_estado_equipo(self, codigo, novo_estado):
        for e in self.__equipos:
            if e.get_codigo() == codigo:
                e.set_estado(novo_estado)
                return                         # ¡IMPORTANTE! sin esto lanza siempre la excepción
        raise EquipoNonExisteError("O equipo non existe")

    def __str__(self):
        return f"Aula {self.__nome} - {self.numero_equipos()}/{self.__num_max_equipos} equipos rexistrados"
```

- `get_equipos()` → `return self.__equipos` (la lista entera, sin `for`).
- Prueba típica con máximo 2 y códigos `A, A, B, C` → debe dar `0, -1, 1, -2`.
- Si la lista admite `None` (posiciones libres): al contar o recorrer, ignora los `None`.

### Buscar la posición (devuelve un `int`)

```python
def buscar_aula(self, nome_aula):
    for i in range(len(self.__aulas)):
        if self.__aulas[i].get_nome() == nome_aula:
            return i
    return -1          # cuidado: lista[-1] NO da error, es el último
```

Usarlo siempre así:

```python
pos = self.buscar_aula(nome)
if pos == -1:
    print("A aula non existe")
else:
    aula = self.__aulas[pos]
```

---

## 5. Ordenar con bucles (burbuja)

Clasificación: por puntos de mayor a menor y, si empatan, por diferencia ganados-perdidos.

```python
def get_clasificacion(self):
    lista = self.__equipos.copy()                 # no tocar la original
    for i in range(len(lista) - 1):
        for j in range(len(lista) - 1 - i):
            a, b = lista[j], lista[j + 1]
            clave_a = (a.get_puntos(), a.get_ganhados() - a.get_perdidos())
            clave_b = (b.get_puntos(), b.get_ganhados() - b.get_perdidos())
            if clave_a < clave_b:                 # mal ordenados → intercambiar
                lista[j], lista[j + 1] = b, a
    return lista
```

Con `sorted` (si se permite):

```python
sorted(lista, key=lambda e: (e.get_puntos(), e.get_ganhados() - e.get_perdidos()), reverse=True)
```

---

## 6. Cadenas: separar y limpiar

| Quiero | Código |
|---|---|
| Quitar espacios y salto de línea | `linea.strip()` |
| Separar por comas | `linea.strip().split(",")` |
| Quitar el espacio que queda delante | `partes[1].strip()` |
| Separar por espacio **o** guion | `texto.replace("-", " ").split()` |
| Número dentro de `"16 GB"` | `int(partes[2].split()[0])` |
| Comprobar que es número | `int(x)` (lanza `ValueError` solo) |

> ⚠️ `texto.split("," or " ")` **no** funciona: `"," or " "` vale `","`.

### Partido: `"equipo1-equipo2 n1-n2"`

```python
def rexistrar_encontro(self, encontro_resultado):
    partes = encontro_resultado.split()          # ['Celta-Depor', '2-1']
    nomes = partes[0].split("-")
    goles = partes[1].split("-")
    equipo1 = self.get_equipo(nomes[0])
    equipo2 = self.get_equipo(nomes[1])
    n1 = int(goles[0])                           # ValueError si no es número
    n2 = int(goles[1])

    if equipo1 is None or equipo2 is None:
        raise EquipoNonExisteError("Algún equipo non existe")

    if n1 > n2:
        equipo1.add_victoria(); equipo2.add_perdido()
    elif n1 < n2:
        equipo2.add_victoria(); equipo1.add_perdido()
    else:                                        # elif, NO un segundo if
        equipo1.add_empate(); equipo2.add_empate()
```

### Nombre y puntos: `"martin-100"` o `"martin 100"`

```python
partes = nome_e_puntos.replace("-", " ").split()
nome = partes[0]
puntos = int(partes[1])           # llegan como texto → int
xogador = self.get_xogador(nome)
if xogador is None:
    raise XogadorNonExisteError("Xogador inexistente")
xogador.set_puntos(puntos)
return xogador.get_puntuacion()
```

---

## 7. Ficheros

### Abrir y modos

```python
with open("fichero.txt", "r", encoding="utf-8") as f:   # "r" leer, "w" escribir (BORRA), "a" añadir
    ...
```

### Leer

```python
with open("notas.txt", "r", encoding="utf-8") as f:
    nome = f.readline().strip()        # solo la 1ª línea
    for linea in f:                    # sigue desde la 2ª
        if linea.strip() == "":
            continue                   # salta líneas vacías
        partes = linea.strip().split(",")
```

### Escribir

```python
with open("saida.txt", "w", encoding="utf-8") as f:    # abrir UNA vez, fuera del for
    for nome, nota in datos:
        f.write(f"{nome} - {nota}\n")                  # \n al final de cada línea
```

> Abrir con `"w"` **dentro** del bucle borra lo anterior en cada vuelta.

### Acumular (suma y media)

```python
suma = 0
cantidade = 0                     # ANTES del bucle
for ...:
    suma += nota
    cantidade += 1
media = suma / cantidade          # DESPUÉS del bucle (si cantidade > 0)
```

### Importar un aula (devuelve una TUPLA)

Fichero:

```
Aula8
PC1A8, RYZEN 7 7524 U, 16 GB, 512 GB, operativo
PC2A8, RYZEN 7 7524 U, 8 GB, 512 GB, mantemento
```

```python
def importar_aula(ruta):
    equipos = []                                   # ANTES del for (no dentro)
    with open(ruta, "r", encoding="utf-8") as f:
        nome_aula = f.readline().strip()
        for linea in f:
            if linea.strip() == "":
                continue
            partes = linea.strip().split(",")
            codigo = partes[0].strip()
            procesador = partes[1].strip()
            ram = int(partes[2].split()[0])        # "16 GB" → 16
            disco = int(partes[3].split()[0])
            estado = partes[4].strip()

            equipo = Equipo(codigo, procesador, ram, disco)
            equipo.set_estado(estado)              # set_estado devuelve None:
            equipos.append(equipo)                 # añade la VARIABLE, no la llamada
    return (nome_aula, equipos)                    # fuera del for
```

Usarla (añadir cada equipo por separado, **no** la lista entera):

```python
nome_aula, equipos = importar_aula("aula8.txt")    # desempaquetar la tupla
aula = Aula(nome_aula, len(equipos))
for equipo in equipos:
    aula.add_equipo(equipo)
```

### Errores típicos al importar

| Error | Causa |
|---|---|
| `ValueError: invalid literal for int()` | `"16 GB"` sin `split()[0]`, o campo con espacios |
| `ValueError: Estado inválido` | estado con espacio delante (`" operativo"`): falta `strip()` |
| `IndexError: list index out of range` | línea vacía o con menos campos |
| `AttributeError: 'list' has no attribute ...` | metiste la lista entera con `add_equipo(lista)` |
| `FileNotFoundError` | ruta mal: Python busca desde la carpeta de ejecución |
| Salen `None` en la lista | hiciste `append(Equipo(...).set_estado(...))` |

### Formato `Asento: nnn clase nomeViaxeiro|libre`

```python
# línea: "Asento: 012 turista Ana"   o   "Asento: 013 business libre"
partes = linea.strip().split()
numero = partes[1]
clase = partes[2]
nome = " ".join(partes[3:])               # por si el nombre tiene espacios
asento = Asento(numero, clase)
if nome != "libre":
    asento.ocupado = True
    asento.pasaxeiro = nome
asentos.append(asento)
```

### CSV

Un CSV es un **TXT con cabecera**, así que se puede leer igual saltando la primera línea:

```python
with open("asentos.csv", "r", encoding="utf-8") as f:
    f.readline()                          # salta la cabecera (Numero,Clase)
    for linea in f:
        if linea.strip() == "":
            continue
        numero, clase = linea.strip().split(",")
```

Con el módulo `csv` (la cabecera da los nombres de columna):

```python
import csv
with open("asentos.csv", "r", encoding="utf-8", newline="") as f:
    for fila in csv.DictReader(f):                    # fila = {"Numero": "1", "Clase": "business"}
        asentos.append(Asento(fila["Numero"], fila["Clase"]))
```

- Todo llega como **texto** → `int(...)` si hace falta.
- La cabecera distingue mayúsculas: `fila["Numero"]` ≠ `fila["numero"]`.
- Separador `;` → `csv.DictReader(f, delimiter=";")`.

### Crear asientos (10 % business, 20 % preferente, resto turista, sin el 13)

```python
def crear_asentos(n):
    asentos = []
    n_business = int(n * 0.10)
    n_preferente = int(n * 0.20)
    for numero in range(1, n + 1):
        if numero == 13:
            continue                                  # se ignora
        if numero <= n_business:
            clase = "business"
        elif numero <= n_business + n_preferente:
            clase = "preferente"
        else:
            clase = "turista"
        asentos.append(Asento(str(numero), clase))
    return asentos

def primeiro_libre(asentos, clase):
    for a in asentos:
        if a.clase == clase and not a.ocupado:
            return a
    return None
```

(El enunciado no aclara si el 10 % se calcula antes o después de saltar el 13: elige una opción y coméntala en el código.)

---

## 8. Menú con control de errores

```python
def menu(self):
    while True:
        print("1. Crear aula\n2. Crear equipo\n3. Eliminar equipo")
        print("4. Cambiar estado\n5. Importar aula\n0. Saír")
        try:
            opcion = int(input("Opción: "))
        except ValueError:
            print("Introduce un número")
            continue                                   # vuelve al principio del while

        match opcion:
            case 1:
                nome = input("Nome da aula: ")
                if self.buscar_aula(nome) != -1:
                    print("Xa existe unha aula con ese nome")
                else:
                    try:
                        maximo = int(input("Máximo de equipos: "))
                    except ValueError:
                        print("O máximo debe ser un número")
                    else:                              # solo si no hubo error
                        self.__aulas.append(Aula(nome, maximo))
                        print("Aula creada")

            case 2:
                pos = self.buscar_aula(input("Nome da aula: "))
                if pos == -1:
                    print("A aula non existe")
                else:
                    codigo = input("Código: ")
                    procesador = input("Procesador: ")
                    try:
                        ram = int(input("RAM (GB): "))
                        disco = int(input("Disco (GB): "))
                    except ValueError:
                        print("RAM e disco deben ser números")
                    else:
                        res = self.__aulas[pos].add_equipo(Equipo(codigo, procesador, ram, disco))
                        if res == -1:
                            print("Xa existe un equipo con ese código")
                        elif res == -2:
                            print("A aula está chea")
                        else:
                            print("Equipo engadido")

            case 3:
                pos = self.buscar_aula(input("Nome da aula: "))
                if pos == -1:
                    print("A aula non existe")
                else:
                    if self.__aulas[pos].eliminar_equipo(input("Código: ")):
                        print("Equipo eliminado")
                    else:
                        print("O equipo non existe")

            case 4:
                pos = self.buscar_aula(input("Nome da aula: "))
                if pos == -1:
                    print("A aula non existe")
                else:
                    codigo = input("Código: ")
                    estado = input("Novo estado: ")
                    try:
                        self.__aulas[pos].cambiar_estado_equipo(codigo, estado)
                        print("Estado cambiado")
                    except EquipoNonExisteError as e:
                        print(e)
                    except ValueError as e:
                        print(e)

            case 5:
                ruta = input("Ficheiro: ")
                try:
                    nome, equipos = importar_aula(ruta)
                except FileNotFoundError:
                    print("O ficheiro non existe")
                except (ValueError, IndexError):
                    print("Formato do ficheiro incorrecto")
                else:
                    aula = Aula(nome, len(equipos))
                    for e in equipos:
                        aula.add_equipo(e)
                    self.__aulas.append(aula)
                    print("Aula importada")

            case 0:
                print("Saíndo...")
                break                                   # sale del while

            case _:
                print("Opción non válida")
```

Reglas:
- Buscar la aula con `buscar_aula` y avisar si no existe **antes** de pedir más datos.
- **No** recorrer la lista de aulas con un `for` en cada opción: usa `self.__aulas[pos]`.
- Al usar objetos, se llaman con el nombre del objeto: `equipo1.add_victoria()`, **no** `equipo1.self.add_victoria()`.
- Programa que lanza todo: `if __name__ == "__main__":` con `xestor.menu()`.

### Gestor que crea el torneo desde una lista de nombres

```python
class TorneoXestor:
    def __init__(self, nome, max_equipos, nomes):
        self.__torneo = Torneo(nome, max_equipos)
        for n in nomes:
            self.__torneo.add_equipo(Equipo(n))
```

- El gestor **habla con el usuario** (`input`/`print`); la clase `Torneo` **hace el trabajo** (sin `input`).
- Validar en el menú: nombres existentes, que los dos equipos sean distintos y mensajes de éxito/fracaso.

---

## 9. Herencia y UML (por si entra)

```python
class Barco:
    def __init__(self, nome, matricula, consumo):
        self._nome = nome                # _ protegido: las hijas lo ven
        self._matricula = matricula
        self._consumo = consumo          # l/día

    def calculo_custe_consumo(self, dias: int, prezo: float) -> float:
        return self._consumo * dias * prezo

    def __str__(self):
        return f"{self._nome} ({self._matricula}) - {self._consumo} l/día"


class BarcoAuxiliar(Barco):
    def __init__(self, nome, matricula, consumo, capacidade_fuel):
        super().__init__(nome, matricula, consumo)       # llama al constructor del padre
        self._capacidade_fuel = capacidade_fuel

    def __str__(self):
        return super().__str__() + f" | Fuel: {self._capacidade_fuel} l"
```

- Hija: `class Hija(Padre):` + `super().__init__(...)`.
- Con `__x` (doble guion bajo) las hijas **no** acceden directamente: usa `_x` o getters.
- UML: de lo **más genérico** (arriba) a lo más específico (abajo). Flecha de herencia hacia el padre.
- Sin herencia el ejercicio vale el 50 %, con herencia el 100 %.

---

## 10. Fallos que ya me marcaron (no repetir)

1. `self.__ganhados()` con paréntesis → es `self.__ganhados`.
2. `add_victoria(valor)` con parámetro → no lo lleva, suma 1.
3. Guardar el resultado de un cálculo en un atributo dentro del `get_`.
4. Setter de un atributo "non modificable".
5. `add_equipo` que **asigna antes de comprobar**.
6. `==` entre objetos en vez de comparar **códigos**; `>` en vez de `>=`.
7. `return` dentro del `for` que devuelve solo el primer elemento (`get_equipos`).
8. Falta de `return` tras encontrar el elemento → la excepción salta siempre.
9. Dos `if` seguidos donde tocaba `if / elif / else` (los dos equipos ganaban).
10. Estado inválido que se ignora en vez de lanzar `ValueError`.
11. Poner el `print` dentro del `for` (el aviso sale varias veces).
12. Excepción sin tratar: "Excepcións 0" en febrero.
13. `equipos = []` dentro del bucle de lectura; `append` de la lista entera.
14. Abrir el fichero de salida con `"w"` dentro del bucle.
15. `__str__` que usa un atributo que no existe, o un método sin `()`.
