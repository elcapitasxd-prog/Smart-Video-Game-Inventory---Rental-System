juegos = []
alquilados = []

def menu():
    print("1. Agregar juego")
    print("2. Alquilar juego")
    print("3. Devolver juego")
    print("4. Ver juegos")
    print("5. Ver juegos alquilados")
    print("6.  Salir ")  

def agregar_juego():
    print("dame el nombre del juego:")
    nombre_del_juego = str(input(":").strip().lower())
    print("dame la plataforma del juego:")
    plataforma_del_juego = str(input(":").strip().lower())
    print("dame las copias del juego:")
    try:
        copias = int(input(":"))
    except ValueError:
        print("ingrese un numero valido")
        return
    if copias   <= 0:
        print("ingrese una cantidad mayor a 0")
        return
    
    estado = "disponible"

    if len(juegos) == 0:
        id_nueva = 1
    else:
        id_nueva = juegos[-1]["id"] + 1
   
    juegos.append({"id":id_nueva , "titulo":nombre_del_juego, "plataforma":plataforma_del_juego , "copias":copias, "estado":estado})

    print("juego agregado")

def alquilar_juego():
    if len(juegos) == 0:
        print("no hay juegos disponibles")
        return

    print("dame el id del juego a alquilar")
    try:
        id_buscar = int(input(":"))
    except ValueError:
        print("ingrese un numero valido")
        return
    for p in juegos:
        if p["id"] == id_buscar:
            print("juego encontrado")
            print("dame tu nombre:")
            nombre_del_cliente = str(input(":").strip().lower())
            if p["copias"] == 0:
                estado = "agotado"
            else:
                estado = "alquilado"
            
            p[ "copias"] -= 1

            alquilados.append({"id":id_buscar , "titulo":p["titulo"] , "plataforma":p["plataforma"] , "cliente":nombre_del_cliente, "estado":estado})
            print("juego alquilado")

def devolver_juego():
    if len(alquilados) == 0:
        print("no hay juegos alquilados")
        return

    print("dame el nombre del cliente que devuelve el juego")
    nombre_del_cliente = str(input(":").strip().lower())
    for a in alquilados:
        if a["cliente"] == nombre_del_cliente:
            print("juego encontrado")
            for p in juegos:
                if p["id"] == a["id"]:
                    p["copias"] += 1
                    alquilados.remove(a)
                    if p["copias"] > 0:
                        p["estado"] = "disponible"
                    else: 
                        p["estado"] = "agotado"
                 
                    print("juego devuelto")
                    return
                
    print("juego no encontrado")
  
def ver_juegos():
    if len(juegos) == 0:
        print("no hay juegos disponibles")
        return

    print("  //  Id  //  titulo  //  plataforma  //  copias  //  estado  //")
    for p in juegos:
        print(f" //  {p['id']}  //  {p['titulo']}  //  {p['plataforma']}  //  {p['copias']}  //  {p['estado']}  //   ")

def ver_juegos_alquilados():   
    if len(alquilados) == 0:
        print("no hay juegos alquilados")
        return

    print("  //  Id  //  titulo  //  plataforma  //  cliente  //  estado  //")
    for a in alquilados:
        print(f" //  {a['id']}  //  {a['titulo']}  //  {a['plataforma']}  //  {a['cliente']}  //  {a['estado']}  //   ")

def salir():
    print("gracias por usar el programa")
    exit()

def main():
    while True:
        menu()
        opcion = input("elige una opcion: ")
        if opcion == "1":
            agregar_juego()
        elif opcion == "2":
            alquilar_juego()
        elif opcion == "3":
            devolver_juego()
        elif opcion == "4":
            ver_juegos()
        elif opcion == "5":
            ver_juegos_alquilados()
        elif opcion == "6":
            salir()
        else:
            print("opcion invalida")
        
main()


    