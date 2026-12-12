import pytest
from calculadora import sumar, dividir


# --- Sección 3: tu primer test ---

def test_sumar_dos_positivos():
    # Arrange: preparar los datos
    a, b = 2, 3

    # Act: ejecutar el comportamiento que se prueba
    resultado = sumar(a, b)

    # Assert: comprobar el resultado esperado
    assert resultado == 5


def test_sumar_negativos():
    assert sumar(-1, -1) == -2


# --- Sección 5: el ciclo de trabajo (TDD) ---

def test_dividir_dos_numeros():
    # Arrange
    a, b = 10, 2

    # Act
    resultado = dividir(a, b)

    # Assert
    assert resultado == 5


# --- Sección 6: pytest.raises ---

def test_dividir_por_cero_lanza_error():
    with pytest.raises(ValueError, match="dividir por cero"):
        dividir(10, 0)


# --- Sección 7: parametrize ---

@pytest.mark.parametrize("a, b, esperado", [
    (2, 3, 5),
    (0, 0, 0),
    (-1, 1, 0),
    (1.5, 1.5, 3.0),
])
def test_sumar_varios_casos(a, b, esperado):
    assert sumar(a, b) == esperado
