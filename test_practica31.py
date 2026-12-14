from librerias import *
import pytest

# Siempre empezar los def con test_ para que se reconozca como test
# cd hacia la carpeta donde esta test_ejemplo.py (cd Clase\Explicaciones_clase\09122026)
# python -m pytest test_ejemplo.py
# pytest -v .\test_ejemplo.py

# 1. CASOS NORMALES (Las 9 combinaciones: 3 compañías x 3 monedas)
# --- NVDA ---
def test_acciones_nvda_euro():
    resultado_esperado = 1562
    resultado_obtenido = convertir_acciones("NVDA", 10, "euro")
    assert resultado_obtenido == resultado_esperado

def test_acciones_nvda_dolar():
    resultado_esperado = 1718.2
    resultado_obtenido = convertir_acciones("NVDA", 10, "dolar")
    assert resultado_obtenido == resultado_esperado

def test_acciones_nvda_libra():
    resultado_esperado = 1296.46
    resultado_obtenido = convertir_acciones("NVDA", 10, "libra")
    assert resultado_obtenido == resultado_esperado

# --- SONY ---
def test_acciones_sony_euro():
    resultado_esperado = 241.6
    resultado_obtenido = convertir_acciones("SONY", 10, "euro")
    assert resultado_obtenido == resultado_esperado

def test_acciones_sony_dolar():
    resultado_esperado = 265.76
    resultado_obtenido = convertir_acciones("SONY", 10, "dolar")
    assert resultado_obtenido == resultado_esperado

def test_acciones_sony_libra():
    resultado_esperado = 200.53
    resultado_obtenido = convertir_acciones("SONY", 10, "libra")
    assert resultado_obtenido == resultado_esperado

# --- BMW ---
def test_acciones_bmw_euro():
    resultado_esperado = 581.2
    resultado_obtenido = convertir_acciones("BMW", 10, "euro")
    assert resultado_obtenido == resultado_esperado

def test_acciones_bmw_dolar():
    resultado_esperado = 639.32
    resultado_obtenido = convertir_acciones("BMW", 10, "dolar")
    assert resultado_obtenido == resultado_esperado

def test_acciones_bmw_libra():
    resultado_esperado = 482.4
    resultado_obtenido = convertir_acciones("BMW", 10, "libra")
    assert resultado_obtenido == resultado_esperado

# 2. CASOS LÍMITE
'''def test_convertir_cero_acciones():
    assert convertir_acciones("nvda", 0, "euro") == 0.0

def test_convertir_con_mayusculas():
    assert convertir_acciones("SoNy", 3, "DOLAR") == 79.73     # round((24.16 * 3) * 1.10, 2)'''
# 3. CASOS DE ERROR
'''def test_convertir_compania_inexistente():
    with pytest.raises(UnboundLocalError):
        convertir_acciones("apple", 5, "euro")

def test_convertir_moneda_inexistente():
    with pytest.raises(UnboundLocalError):
        convertir_acciones("nvda", 5, "yen")'''

'''Vamos a realizar test para:
1. Casos normales (o happy cases) = Cuando se usa con normalidad una funcion
2. Casos límite = Cuando la funcion funciona correctamente, pero está al borde del error
3. Casos de error = Cuando la funcion lanza una excepcion 
'''