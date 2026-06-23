"""
Logica de negocio del sistema gestion de productos
"""
#from utils import validar_str , validar_float
import utils
import sqlite3
import persistencia

     
def crear_producto(productos: list, proximo_id: int) -> dict:
    """
    El Usuario carga los datos del nuevo producto
    datos validados
    Nvo producto se incluye en base Sql
    """
    print ("_"*50)
    print ("         *** ALTA DE PRODUCTOS ***")
    print ("_"*50)
    print ("Nro. del Producto : {proximo_id}")
    nombre =      utils.validar_str("Ingrese Nombre     :", campo="nombre").lower().title().strip()
    descripcion = utils.validar_str("Ingrese Descripcion:", campo="descripcion").lower().title().strip()
    cantidad =    utils.validad_int("Ingrese Stock      :", campo="stock")
    precio =    utils.validar_float("Ingrese Precio     :$", campo= "precio")    
    categoria =   utils.validar_str("Ingrese categoria  :", campo= "categoria").lower().title().strip()
      
    conexion = sqlite3.connect("productos.db")
    cursor = conexion.cursor()
    try:
        persistencia.sql_insertar()
        #(nombre: str, descripcion: str, categoria: str,cantidad:int, precio: float)
        conexion.commit()
        print("El producto nuevo fue registrado con exito")

    except sqlite3.Error as e:
        conexion.rollback()
        print("🚩🚩Error al registrar al producto🚩🚩")
        persistencia.registrar_error()
    finally:
        conexion.close()

def buscarxnombre(productos: list, termino:str)->list:
    """
    muestra el producto solicitadob (sin distinguir mayusculas)
    Args:
        productos (list): Lista completa de productos.
        termino   (str):  Texto a buscar.

    Returns:
        list: Lista (puede estar vacía) con los productos que coinciden.
    """
    
    termino_lower = termino.lower()
    
    resultados = []

    for p in productos:
        if termino_lower in p["nombre"].lower():
            resultados.append(p)

    return resultados
                             
def busqueda_producto_porid(productos: list, id_buscado: int) -> dict | None:
    """
    Devuelve el producto con ese ID, o None si no existe.

    Args:
        productos  (list): Lista completa de productos.
        id_buscado (int):  ID a buscar.

    Returns:
        dict | None: El producto encontrado, o None.
    """
    print ("_"*50)
    print ("        *** BUSQUEDA DE PRODUCTOS POR ID ***")
    print ("_"*50)
    
  
    id_abuscar=input("Ingrese el ID del producto a buscar :")
    conexion= sqlite3.connect(productos.db)
    cursor= conexion.cursor()
    cursor.execute("SELECT * FROM productos WHERE id =?",(id_abuscar,))
    resultados= cursor.fetchall()
    print(resultados)
    print(f"ID  : {productos["id"]}")
    print(f"Nombre      : {productos["nombre"]}")
    print(f"Descripcion : {productos["descripcion"]}")
    print(f"categoria   : {productos["categoria"]}")
    print(f"Cantidad    : {productos['cantidad']}")
    print(f"Precio      : {productos["precio"]}")
 
    conexion.close()
    return None 

def buscar_por_id(productos: list, id_buscado: int) -> dict | None:
    """
    Devuelve el producto con ese ID, o None si no existe.

    Args:
        productos  (list): Lista completa de productos.
        id_buscado (int):  ID a buscar.

    Returns:
        dict | None: El producto encontrado, o None.
    """
    for producto in productos:
        if producto["id"] == id_buscado:
            return producto
    return None

def eliminar_por_id(productos: list, id_a_eliminar: int) -> bool:
    """
    Elimina el producto con el ID indicado de la lista en memoria.

    Args:
        productos       (list): Lista completa de productos.
        id_a_eliminar   (int):  ID del producto a eliminar.

    Returns:
        bool: True si se encontró y eliminó, False si no existía.
    """
    for i, producto in enumerate(productos):
        if producto["id"] == id_a_eliminar:
            productos.pop(i)
            return True
    return False

def listado_producto(productos: list)->None:
    """ 
    Muestra los productos en un listado
    Args:
        productos (list): lista de diccionarios con los productos.
    """
    print ("_"*50)
    print ("         *** LISTADO DE PRODUCTOS ***")
    print ("_"*50)
    if not productos:
        print("🚩🚩 No hay productos registrados 🚩🚩")
        return
    print (F"Indice       Producto     Descricion  Categoria  Cantidad  Precio          ")
    for p in productos:
        print(f"    {p['id']:<8} {p['Nombre']:<12} {p['Descripcion']:<15}{'categoria'} {'Cantidad'} ${p['Precio']} ") 
                                      
        print("Termino, total de prdoductos : {len(productos)}")
                





