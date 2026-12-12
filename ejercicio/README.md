<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/snsi-horizontal-oscuro.png">
    <img src="../assets/snsi-horizontal-color.png" alt="SNSI – San Nicolás Servicios de Ingeniería" width="240">
  </picture>
</p>

# Ejercicio: lleva los tests de rojo a verde 🔴→🟢

Practica lo aprendido en la guía [*Testea como un profesional*](../guia-testing-pytest.md) escribiendo los tests tú mismo. La solución está en [`../ejemplo/`](../ejemplo/).

## Qué viene listo y qué debes escribir

| Ya está hecho                         | Debes escribir                                  |
| ------------------------------------- | ----------------------------------------------- |
| El código a probar (`src/`)           | El cuerpo de cada test en `tests/`              |
| `pytest.ini` y `requirements.txt`     | Las fixtures de `tests/test_fixtures.py`        |
| El LLM falso (`tests/conftest.py`)    | El `parametrize` de `test_sumar_varios_casos`   |

Cada test tiene un docstring que describe el comportamiento que debe verificar y, a veces, una pista.

## Cómo trabajar

1. Prepara el entorno desde esta carpeta (`ejercicio/`):

   ```bash
   python -m venv .venv
   # Windows:      .venv\Scripts\activate
   # Linux/macOS:  source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Ejecuta `pytest`. Todo empieza en **rojo**: cada test pendiente falla con `TODO: escribir este test`.
3. Elige un test, reemplaza el `pytest.fail(...)` por tu código y vuelve a ejecutar:

   ```bash
   pytest tests/test_calculadora.py::test_sumar_dos_positivos
   ```

4. Repite hasta que todo esté en **verde**.

**Meta:** `17 passed, 1 skipped`. El test de integración se salta porque requiere una `API_KEY` y un SDK real.

## Trabaja con git

Guarda tu progreso en una rama propia y deja `main` intacta como punto de partida. Todos los comandos se ejecutan desde esta carpeta (`ejercicio/`).

**1. Crea tu rama de trabajo** (una sola vez):

```bash
git switch -c mi-solucion
```

**2. Por cada test:** escríbelo, ejecútalo hasta verlo en verde y guarda el avance con un commit:

```bash
pytest tests/test_calculadora.py::test_sumar_dos_positivos
git commit -am "test: sumar dos positivos"
```

Un commit por test te deja un historial de tu progreso (`git log --oneline`) y te acostumbra a trabajar en pasos pequeños, como en el ciclo Rojo → Verde → Refactor.

**3. Compara con la solución** cuando termines o si te quedas atascado:

```bash
git diff --no-index tests ../ejemplo/tests                                   # todos los tests
git diff --no-index tests/test_agente.py ../ejemplo/tests/test_agente.py     # un archivo
```

**¿Quieres empezar de nuevo?** Tienes dos opciones:

```bash
# Opción A: un solo archivo vuelve a su estado original
git restore --source main tests/test_agente.py

# Opción B: una rama nueva desde cero (tu rama anterior se conserva)
git switch -c intento-2 main
```

Antes de la opción B, guarda tus cambios con un commit (o descártalos con `git restore .`): git no cambia de rama si hay cambios sin guardar que se perderían.

## Orden sugerido

| Archivo                              | Sección de la guía                 |
| ------------------------------------ | ---------------------------------- |
| `tests/test_calculadora.py`          | 3, 5, 6 y 7 – Fundamentos y TDD    |
| `tests/test_fixtures.py`             | 8 – Fixtures                       |
| `tests/test_agente.py`               | 9.4 – Un test por criterio         |
| `tests/test_resumidor.py`            | 9.5 – `monkeypatch` y `patch`      |
| `tests/integracion/test_llm_real.py` | 9.6 – Integración con el LLM real  |

## Comprueba que tu test detecta errores

Un test en verde no basta: debe fallar cuando el código está mal. Cuando termines un test, rompe a propósito el código que prueba (por ejemplo, cambia `a + b` por `a - b` en `src/calculadora.py`) y confirma que tu test se pone en **rojo**. Después deshaz el cambio.

## Cómo usar un asistente de IA para aprender

Puedes resolver el ejercicio con ayuda de Claude, Copilot u otro asistente. Úsalo como **tutor**, no para que escriba los tests por ti: si los escribe él, el ejercicio queda en verde, pero no habrás aprendido a hacerlo.

El repositorio incluye un [`AGENTS.md`](../AGENTS.md) que les indica a los asistentes que te guíen con pistas en lugar de darte la solución.

**Una buena forma de trabajar:**

1. Intenta el test por tu cuenta.
2. Si te trabas, pide una **pista**, no la solución.
3. Cuando termines, pide una **revisión** de tu test.
4. **Rompe el código** para confirmar que tu test se pone en rojo.
5. Al final, compara con [`../ejemplo/`](../ejemplo/).

**Ejemplos de lo que puedes pedirle:**

| Para…                       | Pídele algo como…                                                      |
| --------------------------- | ---------------------------------------------------------------------- |
| Resolver un error de entorno | *"pytest me da `ModuleNotFoundError: calculadora`, ¿qué pasa?"*        |
| Entender el enunciado       | *"¿Qué tengo que verificar en `test_el_prompt_incluye_el_ticket`?"*    |
| Destrabarte                 | *"Dame una pista para el test de dividir por cero, sin la solución"*   |
| Leer un fallo               | *"Explícame esta salida de pytest, ¿qué significa la línea con `E`?"*  |
| Revisar tu trabajo          | *"Revisa mi test: ¿verifica de verdad el comportamiento del docstring?"* |
| Ir más allá                 | *"¿Qué otros casos borde debería probar en `clasificar_ticket`?"*      |
| Comparar con la solución    | *"Compara mi `test_agente.py` con el de `../ejemplo/` y explícame las diferencias"* |

**Evita:**

- Pedir "escribe todos los tests del ejercicio".
- Aceptar un test que no sabrías explicar línea por línea.
- Saltarte el rojo: si nunca viste fallar tu test, no sabes si detecta algo.
