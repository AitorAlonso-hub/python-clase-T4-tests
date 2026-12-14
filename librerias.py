def sumatorio(numero : int) -> int:
    if numero < 0:
        raise ValueError("El número debe ser cero o superior")
    sumatorio = 0
    for i in range(1,numero+1):
        sumatorio += i
    return sumatorio

NVDA = 156.20
SONY = 24.16
BMW = 58.12

EURO_DOLAR = 1.10
EURO_LIBRA = 0.83


def convertir_acciones(compania, acciones, moneda):
    
    if not isinstance(compania, str):
        raise TypeError("La compania debe ser un string")
    if not isinstance(acciones, int) and not isinstance(acciones, bool):
        raise TypeError("Las acciones deben ser un número entero")
    if not isinstance(moneda, str):
        raise TypeError("La moneda debe ser un string")
    
    compania = compania.lower()
    moneda = moneda.lower()

    if acciones < 0:
        raise ValueError("El número de acciones no puede ser negativo")
    if compania not in ["nvda", "sony", "bmw"]:
        raise ValueError("Compania no válida")
    if moneda not in ["euro", "dolar", "libra"]:
        raise ValueError("Moneda no válida")

    valor_acciones = 0
    if compania == "nvda":
        valor_acciones = acciones * NVDA
    if compania == "sony":
        valor_acciones = acciones * SONY
    elif compania == "bmw":
        valor_acciones = acciones * BMW

    if moneda == "euro":
        pass
    if moneda == "dolar":
        valor_acciones = valor_acciones * EURO_DOLAR
    if moneda == "libra":
        valor_acciones = valor_acciones * EURO_LIBRA

    return round(valor_acciones,2)
