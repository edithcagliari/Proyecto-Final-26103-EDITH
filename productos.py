"""
Logica de negocio del sistema gestion de productos
"""
#from utils import validar_str , validar_float
import utils
import sqlite3
import persistencia

def alta_producto(productos: list, proximo_id: int) ->dict:
    """
    Pide los datos del nuevo producto al usuario y lo guarda.

    Args:
        productos   (list): Lista en memoria donde se agrega el producto.
        proximo_id  (int):  ID que se asignará al nuevo producto.

    Returns:
        dict: El producto recién creado.
    """
   # crea tabla si no exixte
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    descripcion TEXT NOT NULL,
    cantidad REAL NOT NULL,                             
    precio REAL NOT NULL,
    categoria TEXT NOT NULL               
    )
    ''')
    print("Tabla 'productos' creada exitosamente.")
   
    
    print ("_"*50)
    print ("         *** ALTA DE PRODUCTOS ***")
    print ("_"*50)
    print ("Nro. del Producto : {proximo_id}")
    nombre =      utils.validar_str("Ingrese Nombre     :", campo="nombre").lower().title().strip()
    descripcion = utils.validar_str("Ingrese Descripcion:", campo="categoria").lower().title().strip()
    cantidad =    utils.validad_int("Ingrese Stock      :", campo="stock")
    precio =    utils.validar_float("Ingrese Precio     :$", campo= "precio")    
    categoria =   utils.validar_str("Ingrese categoria  :", campo= "categoria").lower().title().strip()
      
    try:
        conexion.excute("BEGIN TRANSACTION")
        cursor.execute ("INSERT INTO productos (proximo_id,nombre,descripcion,cantidad,precio,categoria ) VALUE (?,?,?,?,?)", 
                        (id,nombre,descripcion,cantidad,precio,categoria) )
        conexion.commit()
        print("El producto nuevo fue registrado con exito")
    except sqlite3.Error as e:
        conexion.rollback()
        print("Error al registrar al producto")
        persistencia.registrar_error()
    finally:
        conexion.close()

    

def busqueda_producto_pornombre(productos: list, termino:str)->list:
    """
    muestra el producto solicitadob (sin distinguir mayusculas)
    Args:
        productos (list): Lista completa de productos.
        termino   (str):  Texto a buscar.

    Returns:
        list: Lista (puede estar vacía) con los productos que coinciden.
    """
    print ("_"*50)
    print ("        *** BUSQUEDA DE PRODUCTOS POR NOMBRE***")
    print ("_"*50)
    conexion= sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    #produc_abuscar = termino.lower()
   
    produc_abuscar=str(input("Ingrese el producto a buscar :")).lower().title().strip()

    cursor.execute("SELECT * FROM productos WHERE nombre=?",(produc_abuscar,))
    #for p in productos:
    #    if produc_abuscar in p["nombre"].lower():
    #        resultados.append(p)
    resultados= cursor.fetchall()
    print(resultados)
    print(f"ID  : {productos["id"]}")
    print(f"Nombre      : {productos["nombre"]}")
    print(f"Descripcion : {productos["descripcion"]}")
    print(f"Cantidad    : {productos['cantidad']}")
    print(f"Precio      : {productos["precio"]}")
    print(f"categoria   : {productos["categoria"]}")
    
    conexion.close()
    return None
                               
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
    conexion= sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    #produc_abuscar = termino.lower()
   
    id_abuscar=input("Ingrese el ID del producto a buscar :")

    cursor.execute("SELECT * FROM productos WHERE id =?",(id_abuscar,))
    #for p in productos:
    #    if produc_abuscar in p["nombre"].lower():
    #        resultados.append(p)
 

    resultados= cursor.fetchall()
    print(resultados)
    print(f"ID  : {productos["id"]}")
    print(f"Nombre      : {productos["nombre"]}")
    print(f"Descripcion : {productos["descripcion"]}")
    print(f"Cantidad    : {productos['cantidad']}")
    print(f"Precio      : {productos["precio"]}")
    print(f"categoria   : {productos["categoria"]}")
    
    conexion.close()
    return None 




def eliminar_producto_porid(productos: list, id_a_eliminar: int) -> bool:
    """
    Elimina el producto con el ID indicado de la lista en memoria.

    Args:
        productos       (list): Lista completa de productos.
        id_a_eliminar   (int):  ID del producto a eliminar.

    Returns:
        bool: True si se encontró y eliminó, False si no existía.
    """
    conexion= sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    id_abuscar=input("Ingrese el ID del producto a eliminar :")

    cursor.execute("SELECT * FROM productos WHERE id =?",(id_abuscar,))
    #for p in productos:
    #    if produc_abuscar in p["nombre"].lower():
    #        resultados.append(p)
    resultados= cursor.fetchall()
    print(resultados)
    print(f"ID  : {productos["id"]}")
    print(f"Nombre      : {productos["nombre"]}")
    print(f"Descripcion : {productos["descripcion"]}")
    print(f"Cantidad    : {productos['cantidad']}")
    print(f"Precio      : {productos["precio"]}")
    print(f"categoria   : {productos["categoria"]}")
    while True:
        res= input(" Esta seguro que quiere elimimar? Si/No").lower().title().strip()
        if res == "No":
            exit
        elif res== "Si":
            cursor.execute("DELETE FROM productos WHERE id =?, (id_abuscar)")
            conexion.commit()
            conexion.close()
            exit
        else:
            print ("Opcion invalida re ingrese")
            continue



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
    print (F"Indice       Producto     Descricion  Cantidad  Precio    Categoria       ")
    for p in productos:
        print(f"    {p['id']:<8} {p['Nombre']:<12} {p['Descripcion']:<15}{'Cantidad'} ${p['Precio']} {'categoria'}") 
                                      
        print("Termino, total de prdoductos : {len(productos)}")


def pedir_id_eliminar() -> int:
    """
    Pide el ID del producto a eliminar
    """
    listado_producto()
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