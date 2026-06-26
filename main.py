

import menu
import productos as produc
import persistencia as db
import utils

def alta_producto(productos: list) -> None:
    """
    Agregar  uno o más productos.
    """
    db.crear_tabla()
    datos = db.cargar_json()
    while True:
        print(" ingrese a crear nvo producto")
        print ("_"*70)
        print ("         *** ALTA DE PRODUCTOS ***")
        print ("_"*70)
        nombre =      utils.validar_str("Ingrese Nombre      : ", campo="nombre")
        descripcion = utils.validar_str("Ingrese Descripcion : ", campo="descripcion")
        categoria =   utils.validar_str("Ingrese categoria   : ", campo="categoria")
        cantidad =    utils.validar_int("Ingrese Cantidad    : ", minimo=0)
        precio =    utils.validar_float("Ingrese Precio      :$", minimo=0.01)
        datos_nuevos = {"nombre":nombre, "descripcion":descripcion, "categoria":categoria, "cantidad":cantidad, "precio":precio} 
        id = produc.crear_producto(datos_nuevos) #,nuevo_id)
   
        datos_nuevos["id"]=id
        datos.append(datos_nuevos)
        if db.guardar_json(datos):
            print(f"\n   Agregado y guardado (ID: {id}).")
        else:
            print("\n 🚩🚩Producto en memoria pero no se pudo guardar en disco.🚩🚩")
        if not menu.preguntar_continuar("agregar"):
            break

def busqueda_producto_pornombre(lista_productos: list) -> None:
    """ Buscar producto/s por nombre."""
    while True:
        termino     = menu.pedir_termino_busqueda()
        encontrados = produc.buscarxnombre(lista_productos, termino)
        if encontrados:
            print(f"\n  Se encontraron {len(encontrados)} resultado(s):")
            menu.mostrar_lista_productos(encontrados)
        else:
                print(f"\n 🚩🚩No se encontraron productos con '{termino}'🚩🚩.")
        if not menu.preguntar_continuar("buscar"):
            break

def eliminar_producto_porid(lista_productos: list) -> None:
    """ Muesta todos los productos y se puede eliminar un producto por ID."""
    if not lista_productos:
        print("\n 🚩🚩 No hay productos para eliminar.🚩🚩")
        return
    menu.mostrar_lista_productos(lista_productos)
    while True:
        id_elegido = menu.pedir_id_eliminar()
        producto   = produc.buscar_por_id(lista_productos, id_elegido)
        if not producto:
            print(f"\n 🚩🚩 No existe ningún producto con ID {id_elegido}.🚩🚩")
        else:
            print("\n  Producto encontrado:")
            menu.mostrar_producto(producto)
            db.sql_eliminar(id_elegido)
            if menu.confirmar_eliminacion(producto["nombre"]):
                produc.eliminar_por_id(lista_productos, id_elegido)
                db.guardar_json(lista_productos)
                print(f"\n Producto eliminado correctamente.")
            else:
                print("\n 🚩🚩 Operación cancelada.🚩🚩")
        if not menu.preguntar_continuar("eliminar"):
            break

def main() -> None:
    """
     Permite ingresar a la opcion seleccionada del menu
    """
    conexion = db.obtener_conexion()
    lista_productos = db.sql_obtener_todos() 
 
    print(f"\n Sistema iniciado." )     
     
    while True:
        menu.mostrar_menu()
        opcion = menu.pedir_opcion()
        if opcion == "1":                     
            alta_producto(lista_productos)
        elif opcion == "2":
            busqueda_producto_pornombre(lista_productos)
        elif opcion == "3":
            produc.busqueda_producto_porid(lista_productos)
        elif opcion == "4":
            produc.listado_producto(lista_productos)
        elif opcion== "5":    
            eliminar_producto_porid(lista_productos)
        elif opcion == "6":
            produc.reporte_precio(lista_productos)
        elif opcion == "7":    
            conexion.close()
            print("Gracias por utilizar nuestro sistema")
            break
        else:
            print ("🚩🚩Opcion ingresada no es valida🚩🚩")

if __name__ == "__main__":
    main()
   

