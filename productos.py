"""
Logica de negocio del sistema gestion de productos
"""
#from utils import validar_str , validar_float
import utils
import sqlite3
import persistencia as db
import productos as produc
     
def crear_producto(lista_productos):
    """
    El Usuario carga los datos del nuevo producto
    datos validados
    Nvo producto se incluye en base Sql
    """
    # print(" ingrese a crear nvo producto")
    # print ("_"*50)
    # print ("         *** ALTA DE PRODUCTOS ***")
    # print ("_"*50)
    # #print (f"Nro. del Producto : {nuevo_id}")
    # nombre =      utils.validar_str("Ingrese Nombre      : ", campo="nombre")
    # descripcion = utils.validar_str("Ingrese Descripcion : ", campo="descripcion")
    # categoria =   utils.validar_str("Ingrese categoria   : ", campo="categoria")
    # cantidad =    utils.validar_int("Ingrese Cantidad    : ", minimo=0)
    # precio =    utils.validar_float("Ingrese Precio      :$", minimo=0.01)    
    
    nombre = lista_productos["nombre"]
    descripcion = lista_productos["descripcion"]    
    categoria = lista_productos["categoria"]
    cantidad = lista_productos["cantidad"]
    precio = lista_productos["precio"]
    #print(lista_productos)

    conexion = sqlite3.connect("ARCHIVO_DB")
    conexion.row_factory = sqlite3.Row
    cursor = conexion.cursor()
#----------------------
    try:
        cursor.execute("INSERT INTO productos ( nombre, descripcion, categoria, cantidad, precio) VALUES (?, ?, ?, ?, ?)",
        (nombre, descripcion, categoria, cantidad, precio))
        conexion.commit()
        print(f"  Producto agregado correctamente.")
    except sqlite3.Error as e:
        conexion.rollback()
        print(f"\n 🚩🚩 Error al guardar SQL: {e}🚩🚩")

    #conexion.commit()
    
    return cursor.lastrowid

def buscarxnombre(lista_productos: list, termino:str)->list:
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
    for p in lista_productos:
        if termino_lower in p["nombre"].lower():
            resultados.append(p)

    return resultados
                             
def busqueda_producto_porid(lista_productos):
    """
    Devuelve el producto con ese ID, o None si no existe.

    Args:
        productos  (list): Lista completa de productos.
        id_buscado (int):  ID a buscar.

    Returns:
        dict | None: El producto encontrado, o None.
    """
    print ("_"*70)
    print ("        *** BUSQUEDA DE PRODUCTOS POR ID ***")
    print ("_"*70)
  
    id_abuscar=input("Ingrese el ID del producto a buscar :")
    conexion= sqlite3.connect("ARCHIVO_DB")
    cursor= conexion.cursor()
    cursor.execute("SELECT * FROM productos WHERE id =?",(id_abuscar,))
    resultados= cursor.fetchall()
    print(resultados)
    print(f"ID  : {resultados[0][0]}")
    print(f"Nombre      : {resultados[0][1]}")
    print(f"Descripcion : {resultados[0][2]}")
    print(f"categoria   : {resultados[0][3]}")
    print(f"Cantidad    : {resultados[0][4]}")
    print(f"Precio      : {resultados[0][5]}")
 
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

def listado_producto(lista_productos: list)->None:
    """ 
    Muestra los productos en un listado
    Args:
        productos (list): lista de diccionarios con los productos.
    """
    print ("_"*70)
    print ("         *** LISTADO DE PRODUCTOS ***")
    print (" "*70)
    if not lista_productos:
        print("🚩🚩 No hay productos registrados 🚩🚩")
        return
    print (F"Indice       Producto     Descricion  Categoria  Cantidad  Precio          ")
    print ("_"*70)
    for p in lista_productos:
        #print(p)
        print(f"    {p['id']:<8} {p['nombre']:<12} {p['descripcion']:<12} {p['categoria']:<15} {p['cantidad']:<2} ${p['precio']} ") 
 
    print(f"Termino, total de prdoductos : {len(lista_productos)}")
    input("Presiona ENTER para continuar...")            

def reporte_precio(lista_productos: list):
    """
    muestra los productos cuyo precio sea < o = al ingresado por el usuario
    Args:
        productos (list): Lista completa de productos.
        
    Returns:
        list: Lista (puede estar vacía) con los productos que coinciden.
    """
    can=0   
    precio_abuscar =input("Productos cuyo precio sea menor a : $")
  
    print ("_"*70)
    print (F"Indice  Producto       Descricion    Categoria    Cantidad    Precio  ")
    print ("_"*70)
    #precio_abuscar= precio_abuscar()
    conexion= sqlite3.connect("ARCHIVO_DB")
    cursor= conexion.cursor()
    cursor.execute('SELECT * FROM productos WHERE precio <= ? ', (precio_abuscar,))
    productos_filtrados = cursor.fetchall()
    for ARCHIVO_DB in productos_filtrados:
    
        print(f"{ARCHIVO_DB[0]:<8}{ARCHIVO_DB[1]:<15} {ARCHIVO_DB[2]:<15} {ARCHIVO_DB[3]:<12} {ARCHIVO_DB[4]:<10} {ARCHIVO_DB[5]} ")       
        can=1
    if can == 0:
        print("🚩🚩 No hay productos registrados 🚩🚩")
    input("Presiona ENTER para continuar...") 
