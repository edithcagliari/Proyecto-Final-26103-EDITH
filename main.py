import menu 
import productos

while True:

    opcion = menu.pedir_opcion()
    if opcion == "1":
        productos.alta_producto()
    elif opcion== "2":
        productos.busqueda_producto_pornombre()
    elif opcion== "3":
        productos.busqueda_producto_porid()
    elif opcion== "4":        
        productos.listado_producto_()
    elif opcion== "5":
        productos.eliminar_producto_porid()
    elif opcion== "6":
        print ("Gracias por utilizar nuestro sistema")
        break
    else:

        print ("🚩🚩Opcion ingresada no es valida🚩🚩")
        continue 





   