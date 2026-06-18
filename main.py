import menu 

print()


while True:
    menu.menu()
    opcion = menu.pedir_opcion()

    if opcion == "1":
        menu.agregar_producto()
    