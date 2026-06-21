"""
Responsabilidad: mostrar informacion en consola y pedir al usuario opcion crud
este modulo no tiene logica de negocio ni acceso a archivos externos.
"""
import utils

def menu() -> None:
    """ Muestra del menu """
    print("\n" + "=" * 50)
    print("             SISTEMA DE GESTION DE PRODUCTOS ")
    print("=" * 50)
    print("1. Agregar producto")
    print("2. Buscar producto por Nombre")
    print("3. Buscar producto por ID")
    print("4. Listado de  productos")
    print("5. Eliminar producto")
    print("6. Salir")     
    


def pedir_opcion() -> str:
    """ pide y devuelve una opcion elegida por un usuario"""
    return input("Seleccione una opcion (1-6): ")

def preguntar_continuar(accion: str) -> bool:
    """
    continuar en la opcion solicitada
    """
    return utils.preguntar_si_no(f"¿Queres {accion} otro producto?")




