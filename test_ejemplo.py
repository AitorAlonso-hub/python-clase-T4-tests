from librerias import *
import pytest 
# pip install pytest (python -m pip install pytest)

# Siempre empezar los def con test_ con para que se reconozca como test 
def test_sumatorio_de_tres():
    # 1. Arrange (Preparar)
    entrada = 3
    resultado_esperado = 6
    # 2. Act (actuar)
    resultado_obtenido = sumatorio(entrada)
    # 3. Assert (comprobar)
    assert resultado_obtenido == resultado_esperado

# cd hacia la carpeta donde esta test_ejemplo.py (cd Clase\Explicaciones_clase\09122026)
# python -m pytest test_ejemplo.py
# python -m pytest test_ejemplo.py -v

def test_sumatorio_de_cero():
    entrada = 0
    resultado_esperado = 0
    resultado_obtenido = sumatorio(entrada)
    assert resultado_obtenido == resultado_esperado

def test_sumatorio_de_menos_uno():
    with pytest.raises(ValueError, match="El número debe ser cero o superior"):
        sumatorio(-1)
# with pytest.raises(ValueError): es un gestor de contexto que atrapa y verifica el error esperado para que el test pase en verde en lugar de fallar.

'''Vamos a realizar test para:
1. Casos normales (o happy cases) = Cuando se usa con normalidad una funcion
2. Casos límite = Cuando la funcion funciona correctamente, pero está al borde del error
3. Casos de error = Cuando la funcion lanza una excepcion 
'''
