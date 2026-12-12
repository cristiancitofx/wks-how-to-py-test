# Testea como un profesional: pytest de cero a agentes con LLM

***Con TDD y SDD: escribe primero el test, deja que la especificación guíe el código***

> Guía práctica para escribir y ejecutar tests en Python con **pytest**: fundamentos, el ciclo de trabajo Rojo → Verde → Refactor y cómo probar flujos con LLM sin gastar dinero ni depender del azar.

**Para quién es:** personas que ya programan en Python y nunca han escrito tests, o que los escriben sin un método claro.

**Requisitos:** Python 3.10 o superior y uso básico de la terminal.

**Qué aprenderás:**

- Escribir y ejecutar tests con pytest: `assert`, `pytest.raises`, `parametrize` y fixtures.
- Trabajar con el ciclo **Rojo → Verde → Refactor** (TDD) y conectarlo con especificaciones (SDD).
- Probar código que usa LLM sin gastar dinero ni depender de respuestas aleatorias.

**Para practicar:**

- [`ejercicio/`](ejercicio/): el código a probar con los tests por escribir. Cada test describe el comportamiento que debe verificar y empieza en rojo. Instrucciones en su [README](ejercicio/README.md).
- [`ejemplo/`](ejemplo/): la solución, con todo el código de la guía listo para ejecutar.

---

## Índice

**Parte I – Fundamentos**

1. [Por qué testear](#1-por-qué-testear)
2. [Preparar el proyecto](#2-preparar-el-proyecto)
3. [Tu primer test](#3-tu-primer-test)
4. [Ejecutar los tests](#4-ejecutar-los-tests)
5. [El ciclo de trabajo (TDD)](#5-el-ciclo-de-trabajo-tdd)
6. [Probar que algo debe fallar (`pytest.raises`)](#6-probar-que-algo-debe-fallar-pytestraises)
7. [Un test, muchos casos (`parametrize`)](#7-un-test-muchos-casos-parametrize)
8. [Preparar el escenario con fixtures](#8-preparar-el-escenario-con-fixtures)

**Parte II – LLM y agentes**

9. [Testing de flujos LLM y agentes](#9-testing-de-flujos-llm-y-agentes)

**Parte III – Cierre**

10. [Resumen y buenas prácticas](#10-resumen-y-buenas-prácticas)

---

## 1. Por qué testear

Imagina tu código como una **línea de producción**:

- Cada **función** es una máquina.
- Un **test** es un inspector que entrega a la máquina una materia prima conocida y verifica que el producto sea el esperado.
- **pytest** es el jefe de control de calidad: encuentra a todos los inspectores, los ejecuta y entrega un informe de lo que pasó ✅ y lo que falló ❌.

Tener inspectores automáticos te da tres beneficios:

- **Detectas errores antes que el usuario.** Un fallo en un test cuesta segundos; uno en producción cuesta mucho más.
- **Puedes cambiar el código sin miedo.** Si un cambio rompe algo, los tests lo avisan al instante.
- **Los tests documentan el código.** Muestran con ejemplos concretos cómo se usa cada función y qué se espera de ella.

---

## 2. Preparar el proyecto

### 2.1 Instalar pytest

Se recomienda usar un entorno virtual.

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install pytest
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
```

Verificar la instalación:

```bash
pytest --version
```

### 2.2 Estructura de carpetas

```text
mi_proyecto/
├── src/
│   ├── calculadora.py
│   ├── agente.py
│   └── resumidor.py
├── tests/
│   ├── conftest.py          # fixtures compartidas (LLM falso, datos de prueba)
│   ├── test_calculadora.py
│   ├── test_fixtures.py
│   ├── test_agente.py
│   ├── test_resumidor.py
│   └── integracion/
│       └── test_llm_real.py
├── pytest.ini
└── requirements.txt
```

- `src/` contiene el código de la aplicación.
- `tests/` contiene los tests. Es la convención más común, pero también puedes usar `test/`.

No necesitas crear todo ahora: los archivos se van creando a lo largo de la guía.

### 2.3 Configuración mínima (`pytest.ini`)

En la raíz del proyecto, crea `pytest.ini`:

```ini
[pytest]
testpaths = tests
pythonpath = src
```

- `testpaths`: carpeta donde pytest busca los tests. Debe coincidir con el nombre que elegiste (`tests` o `test`).
- `pythonpath`: permite que los tests hagan `from calculadora import ...` aunque el código esté en `src/`. Requiere pytest 7 o superior.

> ⚠️ Sin `pythonpath = src`, el primer test fallará con `ModuleNotFoundError: No module named 'calculadora'`.

---

## 3. Tu primer test

### 3.1 Reglas de nombres

pytest descubre los tests automáticamente si siguen estas reglas:

| Elemento         | Regla                                       | Ejemplo                  |
| ---------------- | ------------------------------------------- | ------------------------ |
| Archivo          | Empieza con `test_` o termina en `_test.py` | `test_calculadora.py`    |
| Función          | Empieza con `test_`                         | `def test_sumar():`      |
| Clase (opcional) | Empieza con `Test` (sin `__init__`)         | `class TestCalculadora:` |

### 3.2 El código y su test

Archivo `src/calculadora.py`:

```python
def sumar(a, b):
    return a + b
```

Archivo `tests/test_calculadora.py`:

```python
from calculadora import sumar


def test_sumar_dos_positivos():
    assert sumar(2, 3) == 5


def test_sumar_negativos():
    assert sumar(-1, -1) == -2
```

**La clave es `assert`** ("afirmo que esto es verdadero"). Si la condición es falsa, el test falla. No se necesitan métodos especiales como `assertEqual`: basta el `assert` normal de Python.

### 3.3 Patrón AAA (Arrange – Act – Assert)

AAA es una forma de organizar el cuerpo de un test en tres pasos. No es una sintaxis especial ni un requisito de pytest; sirve para que quede claro qué se prepara, qué se ejecuta y qué se comprueba:

- **Arrange (preparar):** define los datos, objetos o condiciones que necesita el test.
- **Act (actuar):** ejecuta la acción que se quiere probar, normalmente una llamada a la función bajo prueba.
- **Assert (verificar):** comprueba que el resultado coincide con lo esperado.

```python
def test_sumar_dos_positivos():
    # Arrange: preparar los datos
    a, b = 2, 3

    # Act: ejecutar el comportamiento que se prueba
    resultado = sumar(a, b)

    # Assert: comprobar el resultado esperado
    assert resultado == 5
```

En tests cortos los tres pasos pueden caber en una línea, como en 3.2. Separarlos ayuda cuando el test crece: se ve rápido qué se está probando y dónde buscar si falla.

---

## 4. Ejecutar los tests

| Comando                                                  | Qué hace                                       |
| -------------------------------------------------------- | ---------------------------------------------- |
| `pytest`                                                 | Ejecuta todos los tests                        |
| `pytest -v`                                              | Modo detallado (muestra cada test)             |
| `pytest tests/test_calculadora.py`                       | Ejecuta un archivo                             |
| `pytest tests/test_calculadora.py::test_sumar_negativos` | Ejecuta un solo test                           |
| `pytest -k "sumar"`                                      | Ejecuta tests cuyo nombre contiene "sumar"     |
| `pytest -x`                                              | Se detiene en el primer fallo                  |
| `pytest --lf`                                            | Re-ejecuta solo los que fallaron la última vez |
| `pytest -s`                                              | Muestra los `print()` durante la ejecución     |

### 4.1 Cuando todo pasa

```text
$ pytest -v
tests/test_calculadora.py::test_sumar_dos_positivos PASSED
tests/test_calculadora.py::test_sumar_negativos PASSED
======== 2 passed in 0.01s ========
```

### 4.2 Cuando un test falla

Si el test esperara un valor incorrecto (por ejemplo, `assert sumar(2, 3) == 6`), pytest mostraría:

```text
FAILED tests/test_calculadora.py::test_sumar_dos_positivos

    def test_sumar_dos_positivos():
>       assert sumar(2, 3) == 6
E       assert 5 == 6
E        +  where 5 = sumar(2, 3)

======== 1 failed, 1 passed in 0.02s ========
```

Cómo leerlo:

- `>` marca la línea que falló.
- `E` explica el error: se **obtuvo** `5` y se **esperaba** `6`.
- `where 5 = sumar(2, 3)` muestra de dónde salió el valor.

Leer bien esta salida es la habilidad más importante del ciclo de trabajo de la siguiente sección.

### 4.3 Opciones por defecto

Si quieres usar siempre `-v` sin escribirlo, agrégalo a `pytest.ini`:

```ini
[pytest]
testpaths = tests
pythonpath = src
addopts = -v
```

### 4.4 Extra: cobertura de código

```bash
pip install pytest-cov
pytest --cov=src --cov-report=term-missing
```

Muestra qué porcentaje del código está cubierto por tests y qué líneas faltan.

---

## 5. El ciclo de trabajo (TDD)

**TDD** (*Test-Driven Development*, desarrollo guiado por tests) consiste en escribir **primero el test** y después el código que lo hace pasar. Se trabaja en un ciclo corto de tres fases: **Rojo → Verde → Refactor**.

```mermaid
flowchart TD
    A["📋 Definir el comportamiento esperado"] --> B["✍️ Escribir el test (patrón AAA)"]
    B --> C{"🔴 Ejecutar pytest<br/>¿Falla por el motivo esperado?"}
    C -- No --> B
    C -- Sí --> D["🛠️ Escribir el código mínimo"]
    D --> E{"🟢 Ejecutar pytest<br/>¿Pasa?"}
    E -- No --> D
    E -- Sí --> F["♻️ Refactorizar y volver a ejecutar pytest"]
    F --> A
```

| Fase            | Qué haces                                                                   | Por qué                                                                                                                                  |
| --------------- | --------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| 🔴 **Rojo**     | Escribes un test para algo que aún no existe y lo ejecutas: **falla**.      | Confirmas que el test es capaz de detectar el error. Un test que nunca falló puede estar pasando por casualidad.                         |
| 🟢 **Verde**    | Escribes el **mínimo** código necesario para que el test pase.              | El test define cuándo terminaste; evitas construir lo que nadie pidió.                                                                   |
| ♻️ **Refactor** | Mejoras el código (nombres, duplicación, estructura) sin cambiar qué hace. | Los tests son tu red de seguridad: si rompes algo, lo sabes al instante.                                                                 |

> 💡 **"¿Falla por el motivo esperado?"** Si el test falla por un error de sintaxis o un import mal escrito, no está probando nada todavía: corrige el test antes de tocar el código.

### 5.1 El ciclo en la práctica: agregar `dividir`

**1. Definir el comportamiento:** `dividir(10, 2)` debe devolver `5`.

**2. Escribir el test** en `tests/test_calculadora.py`:

```python
from calculadora import sumar, dividir


def test_dividir_dos_numeros():
    # Arrange
    a, b = 10, 2

    # Act
    resultado = dividir(a, b)

    # Assert
    assert resultado == 5
```

**3. 🔴 Ejecutar y ver el fallo:**

```text
$ pytest
_______ ERROR collecting tests/test_calculadora.py _______
ImportError while importing test module '.../tests/test_calculadora.py'.
...
E   ImportError: cannot import name 'dividir' from 'calculadora'
```

Falla por el motivo esperado: `dividir` todavía no existe.

**4. Escribir el código mínimo** en `src/calculadora.py`:

```python
def dividir(a, b):
    return a / b
```

**5. 🟢 Ejecutar y ver que pasa:**

```text
$ pytest
======== 3 passed in 0.01s ========
```

**6. ♻️ Refactorizar** si hace falta (por ejemplo, agregar anotaciones de tipo) y volver a ejecutar `pytest` para confirmar que todo sigue en verde.

### 5.2 Desde una especificación: SDD

**SDD** (*Spec-Driven Development*, desarrollo guiado por especificaciones) agrega un paso antes del ciclo: redactar una **especificación** con **criterios de aceptación** verificables. Cada criterio se convierte en al menos un test, y cada test se construye con el ciclo TDD.

```text
Spec de la funcionalidad
│
├─ Criterio de aceptación 1 ──► 🔴 → 🟢 → ♻️
├─ Criterio de aceptación 2 ──► 🔴 → 🟢 → ♻️
└─ Criterio de aceptación 3 ──► 🔴 → 🟢 → ♻️
                                        │
                                        ▼
            Todos los criterios en verde = funcionalidad terminada
```

- **SDD** responde: *¿qué tiene que hacer el sistema y cómo sé que está listo?*
- **TDD** responde: *¿cómo lo construyo paso a paso sin romper nada?*

En la [sección 9](#9-testing-de-flujos-llm-y-agentes) verás un ejemplo completo: una spec con criterios de aceptación y los tests que salen de ella.

---

## 6. Probar que algo debe fallar (`pytest.raises`)

A veces el comportamiento correcto es **lanzar un error**. Sigamos el ciclo con un nuevo comportamiento:

**Comportamiento esperado:** dividir por cero debe lanzar `ValueError` con un mensaje claro.

**🔴 Test:**

```python
import pytest
from calculadora import dividir


def test_dividir_por_cero_lanza_error():
    with pytest.raises(ValueError, match="dividir por cero"):
        dividir(10, 0)
```

```text
FAILED tests/test_calculadora.py::test_dividir_por_cero_lanza_error - ZeroDivisionError: division by zero
```

Falla por el motivo esperado: hoy Python lanza su propio `ZeroDivisionError`, no el `ValueError` que pide el comportamiento.

**🟢 Código:**

```python
def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir por cero")
    return a / b
```

`pytest.raises` hace que el test **pase solo si** el bloque `with` lanza esa excepción. El parámetro `match` verifica además el mensaje (acepta una expresión regular).

---

## 7. Un test, muchos casos (`parametrize`)

En lugar de copiar el mismo test varias veces, se le pasa una **tabla de casos**:

```python
import pytest
from calculadora import sumar


@pytest.mark.parametrize("a, b, esperado", [
    (2, 3, 5),
    (0, 0, 0),
    (-1, 1, 0),
    (1.5, 1.5, 3.0),
])
def test_sumar_varios_casos(a, b, esperado):
    assert sumar(a, b) == esperado
```

pytest lo ejecuta como **4 tests independientes**, cada uno con su propio resultado:

```text
tests/test_calculadora.py::test_sumar_varios_casos[2-3-5] PASSED
tests/test_calculadora.py::test_sumar_varios_casos[0-0-0] PASSED
tests/test_calculadora.py::test_sumar_varios_casos[-1-1-0] PASSED
tests/test_calculadora.py::test_sumar_varios_casos[1.5-1.5-3.0] PASSED
```

---

## 8. Preparar el escenario con fixtures

Una **fixture** prepara lo que el test necesita (datos, conexiones, configuraciones) antes de ejecutarlo. Corresponde a la fase **Arrange** del patrón AAA, pero reutilizable.

```python
import pytest


@pytest.fixture
def cliente_ejemplo():
    return {"nombre": "Ana", "saldo": 1000}


def test_cliente_tiene_saldo(cliente_ejemplo):
    assert cliente_ejemplo["saldo"] > 0
```

Basta con poner el **nombre de la fixture como parámetro** del test; pytest la crea e inyecta automáticamente.

### 8.1 Fixtures con limpieza (setup + teardown)

Con `yield`, lo que va antes prepara el escenario y lo que va después lo limpia, aunque el test falle:

```python
import sqlite3

import pytest


@pytest.fixture
def conexion():
    con = sqlite3.connect(":memory:")   # setup
    yield con                           # aquí se ejecuta el test
    con.close()                         # teardown: limpieza
```

### 8.2 Compartir fixtures: `conftest.py`

Las fixtures definidas en `tests/conftest.py` están disponibles para **todos** los tests de esa carpeta y sus subcarpetas, sin necesidad de importarlas.

### 8.3 Fixtures útiles incluidas en pytest

| Fixture       | Uso                                                                  |
| ------------- | -------------------------------------------------------------------- |
| `tmp_path`    | Carpeta temporal única por test (se limpia sola)                     |
| `monkeypatch` | Reemplazar temporalmente funciones, atributos o variables de entorno |
| `capsys`      | Capturar lo que se imprime por consola                               |

---

## 9. Testing de flujos LLM y agentes

### El desafío

Los LLM:

- **No son deterministas:** la misma pregunta puede dar respuestas distintas.
- Son **lentos**.
- **Cuestan dinero** por llamada.

### La solución: separar responsabilidades

| Qué se prueba                                                                          | Cómo                                        | Cuándo                              |
| -------------------------------------------------------------------------------------- | ------------------------------------------- | ----------------------------------- |
| **Tu código** (armar el prompt, parsear la respuesta, decidir herramientas, manejar errores) | Tests unitarios con un **LLM falso (mock)** | Siempre, en cada cambio             |
| **El modelo real** (formato de respuesta, integración)                                 | Tests de integración marcados               | Ocasionalmente o antes de desplegar |

La mayor parte del valor está en la primera fila: tu código es lo que controlas, y se puede probar sin llamar nunca al modelo.

### 9.1 Partir de la spec

Aplicando SDD ([sección 5.2](#52-desde-una-especificación-sdd)), antes de escribir código se definen los criterios de aceptación:

> **Funcionalidad:** clasificar tickets de soporte usando un LLM.
>
> - **CA1:** si el LLM responde "urgente" (sin importar mayúsculas), el resultado es `urgente`.
> - **CA2:** si el LLM responde una categoría desconocida, el resultado es `revisar_manual`.
> - **CA3:** si el LLM no responde JSON válido, se lanza `ValueError`.
> - **CA4:** el prompt enviado al LLM incluye el texto del ticket.
> - **CA5:** se llama al LLM una sola vez por ticket.

### 9.2 Diseñar el código para ser testeable

Recibir el LLM como **parámetro** (inyección de dependencias) permite cambiarlo por uno falso en los tests.

Archivo `src/agente.py`:

```python
import json


def clasificar_ticket(texto: str, llm) -> str:
    prompt = (
        "Clasifica este ticket como 'urgente' o 'normal'. "
        f"Responde en JSON con la clave 'categoria': {texto}"
    )
    respuesta = llm.invoke(prompt)
    datos = json.loads(respuesta)
    categoria = datos.get("categoria", "").lower()

    if categoria not in ("urgente", "normal"):
        return "revisar_manual"
    return categoria
```

### 9.3 Crear un LLM falso en `conftest.py`

Archivo `tests/conftest.py`:

```python
import pytest


class LLMFalso:
    """Simula un LLM que devuelve siempre la respuesta indicada."""

    def __init__(self, respuesta: str):
        self.respuesta = respuesta
        self.ultimo_prompt = None
        self.llamadas = 0

    def invoke(self, prompt: str) -> str:
        self.ultimo_prompt = prompt
        self.llamadas += 1
        return self.respuesta


@pytest.fixture
def crear_llm():
    """Fábrica de LLM falsos: crear_llm('{"categoria": "normal"}')."""
    return LLMFalso
```

`LLMFalso` además **registra** el último prompt y el número de llamadas, lo que permite verificar CA4 y CA5.

### 9.4 Un test por criterio de aceptación

Archivo `tests/test_agente.py`:

```python
import pytest
from agente import clasificar_ticket


def test_clasifica_urgente_sin_importar_mayusculas(crear_llm):  # CA1
    llm = crear_llm('{"categoria": "URGENTE"}')
    assert clasificar_ticket("El servidor se cayó", llm) == "urgente"


def test_respuesta_inesperada_va_a_revision(crear_llm):  # CA2
    llm = crear_llm('{"categoria": "quizás"}')
    assert clasificar_ticket("algo raro", llm) == "revisar_manual"


def test_json_invalido_lanza_error(crear_llm):  # CA3
    llm = crear_llm("esto no es JSON")
    # json.JSONDecodeError hereda de ValueError
    with pytest.raises(ValueError):
        clasificar_ticket("hola", llm)


def test_el_prompt_incluye_el_ticket(crear_llm):  # CA4
    llm = crear_llm('{"categoria": "normal"}')
    clasificar_ticket("Factura duplicada", llm)
    assert "Factura duplicada" in llm.ultimo_prompt


def test_llama_al_llm_una_sola_vez(crear_llm):  # CA5
    llm = crear_llm('{"categoria": "normal"}')
    clasificar_ticket("Consulta", llm)
    assert llm.llamadas == 1
```

✅ Estos tests son **instantáneos, gratuitos y deterministas**, y cada uno está ligado a un criterio de la spec.

### 9.5 Cuando el código crea el cliente internamente

No siempre se puede recibir el LLM como parámetro. Si el código crea el cliente por dentro, se puede **reemplazar temporalmente** la función que lo crea.

Archivo `src/resumidor.py`:

```python
def crear_cliente():
    """Devuelve el cliente del proveedor real (OpenAI, Anthropic, etc.)."""
    from mi_sdk import Cliente   # reemplazar por el SDK que uses
    return Cliente()


def resumir(texto: str) -> str:
    llm = crear_cliente()
    respuesta = llm.invoke(f"Resume en una frase: {texto}")
    return respuesta.strip()
```

**Opción A: `monkeypatch`** (fixture de pytest), en `tests/test_resumidor.py`:

```python
import resumidor


def test_resumir_limpia_espacios(monkeypatch, crear_llm):
    llm = crear_llm("  Un resumen.  ")
    monkeypatch.setattr(resumidor, "crear_cliente", lambda: llm)

    assert resumidor.resumir("texto largo") == "Un resumen."
```

**Opción B: `unittest.mock.patch`** (biblioteca estándar), en el mismo archivo:

```python
from unittest.mock import MagicMock, patch

import resumidor


def test_resumir_con_patch():
    llm = MagicMock()
    llm.invoke.return_value = "Resumen."

    with patch("resumidor.crear_cliente", return_value=llm):
        assert resumidor.resumir("texto") == "Resumen."

    llm.invoke.assert_called_once()
```

En ambos casos el reemplazo se deshace solo al terminar el test.

> 💡 Reemplaza el objeto **donde se usa**, no donde se define: `resumidor.crear_cliente`, no `mi_sdk.Cliente`.

### 9.6 Tests de integración con el LLM real

Validan la **forma** de la respuesta, no el texto exacto, y se **marcan** para ejecutarlos solo cuando se desee.

**1. Registrar la marca** en `pytest.ini` (evita advertencias):

```ini
[pytest]
testpaths = tests
pythonpath = src
addopts = -v
markers =
    integracion: tests que llaman al LLM real (lentos y con costo)
```

**2. Agregar la fixture `llm_real`** a `tests/conftest.py`, que se salta el test si no hay credenciales:

```python
import os


@pytest.fixture
def llm_real():
    if not os.getenv("API_KEY"):
        pytest.skip("Requiere API_KEY")
    from resumidor import crear_cliente
    return crear_cliente()
```

**3. Escribir el test** en `tests/integracion/test_llm_real.py`:

```python
import json

import pytest


@pytest.mark.integracion
def test_llm_real_responde_json_valido(llm_real):
    respuesta = llm_real.invoke('Responde solo con {"categoria": "normal"}')
    datos = json.loads(respuesta)
    assert "categoria" in datos
```

**4. Ejecutar:**

```bash
pytest -m "not integracion"   # día a día: solo los rápidos
pytest -m integracion         # ocasionalmente: los que llaman al LLM real
```

### 9.7 Qué conviene testear en un agente

- [ ] El prompt contiene la información necesaria (contexto, instrucciones, datos del usuario).
- [ ] El parseo de la respuesta funciona con respuestas válidas.
- [ ] El código se comporta bien con respuestas **inválidas o inesperadas**.
- [ ] El agente elige la **herramienta correcta** según la respuesta del LLM.
- [ ] Los reintentos y límites (máximo de iteraciones, timeouts) funcionan.
- [ ] Los errores de la API (timeout, rate limit) se manejan correctamente.

---

## 10. Resumen y buenas prácticas

| Concepto                  | Para qué sirve                        | Analogía                        |
| ------------------------- | ------------------------------------- | ------------------------------- |
| `assert`                  | Verificar un resultado                | El inspector revisa el producto |
| Ciclo Rojo → Verde → Refactor | Construir con seguridad, paso a paso | Medir dos veces, cortar una     |
| `pytest.raises`           | Verificar que se lance un error       | Probar que la alarma suena      |
| `parametrize`             | Muchos casos con un solo test         | Una tabla de pruebas            |
| `fixture` / `conftest.py` | Preparar el escenario                 | El asistente que monta el set   |
| Mock / LLM falso          | Aislar el modelo                      | Un simulador de vuelo           |
| Marcas (`-m`)             | Separar tests rápidos de lentos       | Ensayo general vs. función real |

### Buenas prácticas

1. **Primero el test, y verlo fallar.** Si nunca lo viste en rojo, no sabes si detecta algo.
2. **Un test = un comportamiento.** Nombres descriptivos: `test_json_invalido_lanza_error`.
3. **Tests independientes:** ninguno debe depender del orden o del resultado de otro.
4. **Rápidos por defecto:** los tests lentos o con costo van marcados.
5. **Nunca llamar al LLM real en tests unitarios.**
6. **Probar los casos borde:** vacíos, nulos, respuestas malformadas, errores de red.
7. **Trazabilidad con la spec:** cada criterio de aceptación tiene al menos un test (ver [sección 5.2](#52-desde-una-especificación-sdd)).
