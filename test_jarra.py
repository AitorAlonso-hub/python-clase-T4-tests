from librerias import *
import pytest

# Siempre empezar los def con test_ para que se reconozca como test
# cd hacia la carpeta donde esta test_ejemplo.py (cd Clase\Explicaciones_clase\09122026)
# python -m pytest test_ejemplo.py
# python -m pytest test_ejemplo.py -v

# --- 1. CREACIÓN Y REPRESENTACIÓN (__init__ y __str__) ---
def test_crear_jarra_vacia():
    jarra = Jarra(500)
    assert jarra.capacidad == 500
    assert jarra.contenido == 0

def test_crear_jarra_con_contenido():
    jarra = Jarra(1000, 300)
    assert jarra.capacidad == 1000
    assert jarra.contenido == 300

def test_str_jarra():
    jarra = Jarra(500, 200)
    assert str(jarra) == "Jarra[Capacidad = 500 | Contenido = 200]"

# --- 2. LLENAR Y VACIAR ---
def test_llenar():
    jarra = Jarra(500)
    jarra.llenar()
    assert jarra.contenido == 500

def test_vaciar():
    jarra = Jarra(500, 500)
    jarra.vaciar()
    assert jarra.contenido == 0

# --- 3. SERVIR (Normal y Excepción) ---
def test_servir_normal():
    jarra = Jarra(500, 400)
    jarra.servir(150)
    assert jarra.contenido == 250

def test_servir_todo():
    jarra = Jarra(500, 400)
    jarra.servir(400)
    assert jarra.contenido == 0

def test_servir_cantidad_insuficiente():
    jarra = Jarra(500, 200)
    with pytest.raises(ValueError, match="Cantidad insuficiente"):
        jarra.servir(300)

# --- 4. LLENAR DESDE OTRA JARRA ---
def test_llenar_desde_vacia_la_origen():
    jarra1 = Jarra(500, 300)
    jarra2 = Jarra(1000, 0)
    jarra2.llenar_desde(jarra1)
    assert jarra2.contenido == 300
    assert jarra1.contenido == 0

def test_llenar_desde_sobra_en_origen():
    jarra1 = Jarra(1000, 800)
    jarra2 = Jarra(500, 200)
    jarra2.llenar_desde(jarra1)
    assert jarra2.contenido == 500
    assert jarra1.contenido == 500

def test_llenar_desde_ambas_vacias():
    jarra1 = Jarra(500, 0)
    jarra2 = Jarra(1000, 0)
    jarra2.llenar_desde(jarra1)
    assert jarra2.contenido == 0
    assert jarra1.contenido == 0

# --- 5. EJERCICIO COMPLETO DE CLASE ---
def test_flujo_completo():
    jarra1 = Jarra(500)
    jarra2 = Jarra(1000)
    jarra1.llenar()
    jarra2.llenar()
    jarra2.vaciar()
    jarra1.servir(200)
    jarra2.llenar_desde(jarra1)
    
    assert jarra1.contenido == 0
    assert jarra2.contenido == 300