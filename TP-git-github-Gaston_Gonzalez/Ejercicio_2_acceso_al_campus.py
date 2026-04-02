usuario_correcto = "alumno" 
clave_correcta = "python123" 
intentos = 3
x = 0
fin_de_bucle = True

while intentos > 0 and fin_de_bucle == True:

    print(f"intento numero {x + 1}/3")
    x+=1
    usuario_ingresado = input("ingrese su usuario: ").strip()

    clave_ingresada = input("ingrese su clave: ").strip()

    if usuario_ingresado == usuario_correcto and clave_ingresada == clave_correcta:
        print(f"acceso concedido {usuario_correcto}")
        while True:
            opcion = input("""
        1) Estado
        2) Cambiar clave 
        3) Mensaje 
        4) Salir 
        """)
            
            if not opcion.isdigit() or opcion == "":
                print("solo se permiten numeros")
                continue

            opcion=int(opcion)

            if 1 <= opcion <= 4:

                match opcion :
                    case 1: 
                        print("inscripto")
                        continue
                    case 2:
                        while True:
                            cambio_clave = input("ingrese su nueva clave:")
                            while len(cambio_clave) < 6:
                                print("la clave debe tener al menos 6 digitos")
                                cambio_clave = input("ingrese su nueva clave:")

                            confirmar_clave = input("confirme su nueva clave:")
                            while len(confirmar_clave) < 6:
                                print("la clave debe tener al menos 6 digitos")
                                confirmar_clave = input("confirme su nueva clave:")

                            if cambio_clave == confirmar_clave:
                                print(f"clave cambiada, su nueva clave es {cambio_clave}")
                                break
                            else:
                                print("las claves no coinciden")
                    case 3:
                        print("puedes alcanzar cualquier meta que te propongas")

                    case 4:
                        print("saliendo del menu, adios")
                        fin_de_bucle = False
                        break
                        
            else:
                print("ERROR:opcion fuera de rango")



    else:
        print("credenciales invalidas")
        intentos -= 1
if intentos == 0:
    print("cuenta bloqueada")