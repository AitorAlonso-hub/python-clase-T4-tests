# Cadena caracteres compania_acciones
NVDA = 156.20
SONY = 24.16
BMW = 58.12

# Cadena caracteres moneda_cambio
EURO_DOLAR = 1.10
EURO_LIBRA = 0.83
DOLAR_EURO = 0.91
DOLAR_LIBRA = 0.76
LIBRA_EURO = 1.20
LIBRA_DOLAR = 1.32

def convertir_acciones(compania_acciones : str, n_acciones : int, moneda_cambio : str) -> float:
    compania_acciones = compania_acciones.lower()
    moneda_cambio = moneda_cambio.lower()
    
    if compania_acciones == "nvda":
        if moneda_cambio == "euro":
            valor_acciones = NVDA * n_acciones
        elif moneda_cambio == "dolar":
            valor_acciones = (NVDA * n_acciones) * EURO_DOLAR
        elif moneda_cambio == "libra":
            valor_acciones = (NVDA * n_acciones) * EURO_LIBRA
            
    elif compania_acciones == "sony":
        if moneda_cambio == "euro":
            valor_acciones = SONY * n_acciones
        elif moneda_cambio == "dolar":
            valor_acciones = (SONY * n_acciones) * EURO_DOLAR
        elif moneda_cambio == "libra":
            valor_acciones = (SONY * n_acciones) * EURO_LIBRA
    
    elif compania_acciones == "bmw":
        if moneda_cambio == "euro":
            valor_acciones = BMW * n_acciones
        elif moneda_cambio == "dolar":
            valor_acciones = (BMW * n_acciones) * EURO_DOLAR
        elif moneda_cambio == "libra":
            valor_acciones = (BMW * n_acciones) * EURO_LIBRA

    return round (valor_acciones ,2)

print(convertir_acciones("NVDA", 10, "euro"))
print(convertir_acciones("SONY", 5, "dolar"))
print(convertir_acciones("BMW", 20, "libra"))

print(convertir_acciones("nvda",10,"EURO"))
print(convertir_acciones("Nvda",10,"eURO"))
print(convertir_acciones("SONY", 5, "dólar"))
