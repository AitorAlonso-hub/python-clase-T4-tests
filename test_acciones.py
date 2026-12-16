import pytest
from librerias import convertir_acciones

# convertir_acciones("NVDA", 10, "euro") = 1562,0
'''def test_acciones():
    resultado_obtenido = convertir_acciones("NVDA", 10, "euro")
    resultado_esperado = 1562.0
    assert resultado_obtenido == resultado_esperado'''

# OTRA FORMA DE HACER LO DE ARRIBA PERO CON MÁS VALORES
# Aqui hay que tener 9 casos de prueba
@pytest.mark.parametrize("compania, acciones, moneda, resultado_esperado", [
    ("NVDA", 10, "euro", 1562.0),
    ("NVDA", 10, "dolar", 1718.2),
    ("NVDA", 10, "libra", 1296.46),
    ("SONY", 10, "dolar", 265.76),
    ("SONY", 10, "libra", 200.53),
    ("SONY", 5, "dolar", 132.88),
    ("BMW", 20, "libra", 964.79),
    ("BMW", 10, "euro", 581.2),
    ("BMW", 10, "dolar", 639.32)
])
def test_acciones(compania, acciones, moneda, resultado_esperado):
    resultado_obtenido = convertir_acciones(compania, acciones, moneda)
    assert resultado_obtenido == resultado_esperado

# 3. CASOS DE ERROR
# Aqui hay que tener 6 casos de prueba
# provoca los errores
@pytest.mark.parametrize("compania, acciones, moneda, error, mensaje", [
    (1,5,"euro",TypeError,"La compania debe ser un string"),
    ("nvda","hola","euro",TypeError,"Las acciones deben ser un número entero"),
    ("nvda",5,1,TypeError,"La moneda debe ser un string"),
    ("nvda",-5,"euro",ValueError,"El número de acciones no puede ser negativo"),
    ("hola",5,"euro",ValueError,"Compania no válida"),
    ("nvda",5,"hola",ValueError,"Moneda no válida")
])
def test_errores_acciones(compania, acciones, moneda, error, mensaje):
    with pytest.raises(error, match=mensaje):
        convertir_acciones(compania, acciones, moneda)

# Aqui hay que tener 9 casos de prueba
'''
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
'''

# Aqui hay que tener 6 casos de prueba
'''
if not isinstance(compania, str):
        raise TypeError("La compania debe ser un string")
    if not isinstance(acciones, int) and not isinstance(acciones, bool):
        raise TypeError("Las acciones deben ser un número entero")
    if not isinstance(moneda, str):
        raise TypeError("La moneda debe ser un str")
    
    compania = compania.lower()
    moneda = moneda.lower()

    if acciones < 0:
        raise ValueError("El número de acciones no puede ser negativo")
    if compania not in ["nvda", "sony", "bmw"]:
        raise ValueError("Compania no válida")
    if moneda not in ["euro", "dolar", "libra"]:
        raise ValueError("Moneda no válida")
'''