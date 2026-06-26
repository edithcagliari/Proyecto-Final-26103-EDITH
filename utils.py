"""
Funciones de validación reutilizable en el sistema gestion de datos
"""

def validar_str(mensaje:str, campo: str = "campo") -> str:
    """
    pide un texto al usuario, loop hasta no esta vacío.
    """
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print(f"🚩🚩 El {campo} no puede estar vacio.Re intente.🚩🚩")

def validar_float(mensaje:str, minimo: float = 0.0) -> float:
    """
    Pide un numero decimal al usuario, loop hasta ser valido.
    """
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = float(entrada)
            if valor < minimo:
                print(f"🚩🚩 El valor ingresado debe er mayor o igual a {minimo}🚩🚩.")
            else:
                return valor
        except ValueError:
            print(f" 🚩🚩{entrada} No es un numero valido.Re intente🚩🚩")

def validar_int(mensaje:str, minimo: int = 0) -> int:
    """
    Pide un numero entero al usuario, loop hasta ser valido
    """
   
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = int(entrada)
            if valor < minimo:
                print(f" 🚩🚩El valor debe ser mayor o igual a {minimo}.🚩🚩")
            else:
                return valor
        except ValueError:
            print(f" 🚩🚩{entrada} No es un numero valido. Re intente🚩🚩")

def preguntar_si_no(mensaje:str) -> bool:
    """
    pide confirmacion o negacion
    """
    while True:
        respuesta = input(f"{mensaje} (s/n): ").strip().lower()
        if respuesta == "s":
            return True
        elif respuesta == "n":
            return False
        else:
            print("🚩🚩 Ingresá 's' para sí o 'n' para no.🚩🚩")

def preguntar_continuar(accion: str) -> bool:
    """
    continuar en la opcion solicitada
    """
    return preguntar_si_no(f"¿Queres {accion} otro producto?")
          