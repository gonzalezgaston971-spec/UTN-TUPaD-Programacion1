lunes1="" 
lunes2=""
lunes3=""
lunes4="" 
martes1=""
martes2=""
martes3=""
ocupados_lunes=0
desocupados_lunes=0
ocupados_martes=0
desocupados_martes=0

nombre_operador=input("ingrese su nombre: ").strip().title()
while not nombre_operador.replace(" ","").isalpha() or nombre_operador=="":
    print("el nombre no puede contener numeros o estar vacio")
    nombre_operador=input("ingrese su nombre: ").strip().title()
while True:
    opcion=input("""
1. Reservar turno 
2. Cancelar turno (por nombre) 
3. Ver agenda del día 
4. Ver resumen general 
5. Cerrar sistema
    """).strip()

    if opcion.isdigit():

        opcion=int(opcion)

        if 1 <= opcion <= 5:
            match opcion:
                case 1:
                    while True:
                        nombre_paciente=input("ingrese el nombre del paciente:").strip().title()
                        while not nombre_paciente.replace(" ","").isalpha() or nombre_paciente == "":
                            print("no puede ingresar numeros o estar vacio")
                            nombre_paciente=input("ingrese el nombre del paciente: ").strip().title()
                        
                        reserva_turno=input("""
elija dia para su turno
1)Lunes 
2)Martes
""").strip()
                        while not reserva_turno.isdigit():
                            print("solo se puede ingresar 1 o 2")
                            reserva_turno=input()
                        reserva_turno=int(reserva_turno)
                        if reserva_turno in (1,2):
                            if reserva_turno == 1:
                                if nombre_paciente in (lunes1,lunes2,lunes3,lunes4):
                                    print("el nombre del paciente ya esta registrado a un turno el lunes")
                                    break
                            
                                else: 
                                    if lunes1 == "":
                                        lunes1 = nombre_paciente
                                        print(f"turno numero 1 del dia lunes asignado a el/la paciente:{lunes1}")
                                        break
                                    elif lunes2 == "":
                                        lunes2 = nombre_paciente
                                        print(f"turno numero 2 del dia lunes asignado a el/la paciente:{lunes2}")
                                        break
                                    elif lunes3 == "":
                                        lunes3 = nombre_paciente
                                        print(f"turno numero 3 del dia lunes asignado a el/la paciente:{lunes3}")
                                        break
                                    elif lunes4 == "":
                                        lunes4 = nombre_paciente
                                        print(f"turno numero 4 del dia lunes asignado a el/la paciente:{lunes4}")
                                        break
                                    else:
                                        print("no quedan turnos el lunes")
                                        break
                            else:
                                if nombre_paciente in (martes1,martes2,martes3):
                                    print("el nombre del paciente ya esta registrado el dia martes")
                                    break
                                else:
                                    if martes1 == "":
                                        martes1 = nombre_paciente
                                        print(f"turno asignado a el/la paciente {martes1}")
                                        break
                                    elif martes2 == "":
                                        martes2 = nombre_paciente
                                        print(f"turno asignado a el/la paciente {martes2}")
                                        break
                                    elif martes3 == "":
                                        martes3 = nombre_paciente
                                        print(f"turno asignado a el/la paciente {martes3}")
                                        break
                                    else:
                                        print("no quedan turnos el dia martes")
                                        break
                        else:
                            print("solo puede ingresar 1 o 2")
                        
                case 2:
                    cancelar_turno=input("ingrese el turno que desea cancelar(por nombre del paciente): ").strip().title()
                    while not cancelar_turno.replace(" ","").isalpha() or nombre_paciente == "":
                            print("no puede ingresar numeros o estar vacio")
                            cancelar_turno=input("ingrese el turno que desea cancelar(por nombre del paciente):").strip().title()
                    if lunes1 == cancelar_turno:
                        lunes1 = ""
                        print("su turno fue cancelado")
                    
                    elif lunes2 == cancelar_turno:
                        lunes2 = ""
                        print("su turno fue cancelado")
                    
                    elif lunes3 == cancelar_turno:
                        lunes3 = ""
                        print("su turno fue cancelado")
                    
                    elif lunes4 == cancelar_turno:
                        lunes4 = ""
                        print("su turno fue cancelado")

                    elif martes1 == cancelar_turno:
                        martes1 = ""
                        print("su turno fue cancelado")

                    elif martes2 == cancelar_turno:
                        martes2=""
                        print("su turno fue cancelado")

                    elif martes3 == cancelar_turno:
                        martes3 = ""
                        print("su turno fue cancelado")

                    else:
                        print("no hay turnos asignados a este nombre")             
                    
                case 3:
                        agenda_dias=input("""
elija dia para ver los turnos
1)Lunes 
2)Martes
""").strip()
                        while not agenda_dias.isdigit():
                            print("solo se puede ingresar 1 o 2")
                            agenda_dias=input()

                        agenda_dias=int(agenda_dias)

                        while not agenda_dias in (1,2):
                            print("solo puede ingresar 1 o 2")
                            agenda_dias=input()
                        if agenda_dias == 1:
                            if lunes1 == "":
                                print("turno 1 lunes libre")
                            else:
                                print(f"turno ocupado por: {lunes1}")
                            if lunes2 == "":
                                print("turno 2 lunes libre")
                            else:
                                print(f"turno ocupado por: {lunes2}")
                            if lunes3 == "":
                                print("turno 3 lunes libre")
                            else:
                                print(f"turno ocupado por: {lunes3}")
                            if lunes4 == "":
                                print("turno 4 lunes libre")
                            else:
                                print(f"turno ocupado por: {lunes4}")
                        else:
                            if martes1 == "":
                                print("turno 1 martes libre")
                            else:
                                print(f"turno 1 martes ocupado por: {martes1}")
                            if martes2 == "":
                                print("turno 2 martes libre")
                            else:
                                print(f"turno 2 martes ocupado por: {martes2}")
                            if martes3 == "":
                                print("turno 3 martes libre")
                            else:
                                print(f"turno 3 martes ocupado por: {martes3}")
                case 4:
                    if lunes1 == "":
                        desocupados_lunes+=1
                    else:
                        ocupados_lunes+=1

                    if lunes2 == "":
                        desocupados_lunes+=1
                    else:
                        ocupados_lunes+=1

                    if lunes3 == "":
                        desocupados_lunes+=1
                    else:
                        ocupados_lunes+=1
                    
                    if lunes4 == "":
                        desocupados_lunes+=1
                    else:
                        ocupados_lunes+=1
                    
                    if martes1 == "":
                        desocupados_martes+=1
                    else:
                        ocupados_martes+=1
                    
                    if martes2 == "":
                        desocupados_martes+=1
                    else:
                        ocupados_martes+=1
                    
                    if martes3 == "":
                        desocupados_martes+=1
                    else:
                        ocupados_martes+=1

                    print(f"""
los turnos ocupados el dia lunes son {ocupados_lunes}
los turnos libres del dia lunes son {desocupados_lunes}
los turnos ocupados del dia martes son {ocupados_martes}
los turnos libres del dia martes son {desocupados_martes}""")
                        
                    if ocupados_lunes > ocupados_martes:
                        print("el dia con mas turnos ocupados es el lunes")

                    elif ocupados_martes > ocupados_lunes:
                        print("el dia con mas turnos ocupados es el martes")
                    
                    else:
                        print("hay un empate en la disponibilidad de turnos")
                    
                    ocupados_lunes= 0
                    desocupados_lunes=0
                    ocupados_martes=0
                    desocupados_martes=0
                case 5:
                    break
        else:
            print("debe ingresar numeros entre 1 y 5")

    else:
        print("solo se permiten numeros")