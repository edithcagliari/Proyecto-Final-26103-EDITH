"""
Responsabilidad: mostrar informacion en consola y pedir al usuario opcion crud
este modulo no tiene logica de negocio ni acceso a archivos externos.
"""
import utils

def mostrar_menu() -> None:
    """ Muestra del menu """
    print("\n" + "=" * 70)
    print("             SISTEMA DE GESTION DE PRODUCTOS ")
    print("=" * 70)
    print("1. Agregar producto")
    print("2. Buscar producto por Nombre")
    print("3. Buscar producto por ID")
    print("4. Listado de  productos")
    print("5. Eliminar producto")
    print("6. Reporte : Productos cuyo precio sea menor a $")
    print("7. Salir")     
    


def pedir_opcion() -> str:
    """ pide y devuelve una opcion elegida por un usuario"""
    return input("Seleccione una opcion (1-7): ")

def preguntar_continuar(accion: str) -> bool:
    """
    continuar en la opcion solicitada
    """
    return utils.preguntar_si_no(f"¿Queres {accion} otro producto?")


def pedir_id_eliminar() -> int:
    """
    Pide el ID del producto a eliminar
    """
    return utils.validar_int(f"\nIngresá el ID del producto a eliminar: ",minimo=1)

def confirmar_eliminacion(nombre:str) -> bool:
    """
    Pide confirmacion antes de eliminar un producto
    """
    return utils.preguntar_si_no(f"\n¿Confirmas que queres eliminar '{nombre}'? ")

def pedir_termino_busqueda() -> str:
    """
    Pide el termino de busqueda al usuarios
    """
    return utils.validar_str("\n Ingresa el nombre a buscar: ", campo="término de busqueda")

def mostrar_lista_productos(productos: list) -> None:
    """
    Muestra todos los productos en formato tabla

    Args:
        productos (list): lista de diccionarios con los productos.
    """
    if not productos:
        print("\n🚩🚩 No hay productos cargados.🚩🚩")
        return
    print("\n" + "-" * 70)
    print(f" {'ID':<5} {'NOMBRE':<10} {'DESCRIPCION':<20} {'CATEGORIA' :<10} {'CANTIDAD':<10} {'PRECIO':>10}")
    print("\n" + "-" * 70)
    for p in productos:
        print (f"{p['id']:<5} {p['nombre']:<10} {p['descripcion']:<20} {p['categoria']:<10} {p['cantidad']:<10} ${p['precio']:>10}")
    print("-" *70)
    print(f" Total de productos: {len(productos)}")
    input("Presiona ENTER para continuar...")

def mostrar_producto(productos: dict) -> None:
    """
    Muestra los datos de un producto.
    """
       
    print(f"ID  : {productos["id"]}")
    print(f"Nombre      : {productos["nombre"]}")
    print(f"Descripcion : {productos["descripcion"]}")
    print(f"categoria   : {productos["categoria"]}")
    print(f"Cantidad    : {productos['cantidad']}")
    print(f"Precio      : {productos["precio"]}")
 