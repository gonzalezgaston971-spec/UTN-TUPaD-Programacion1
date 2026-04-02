Vida_del_Gladiador = 100  
Vida_del_Enemigo = 100 
Pociones_de_Vida = 3   
turno_jugador = True 
golpe_pesado=15
rafaga_ligera=5

Vida_del_Gladiador = int(Vida_del_Gladiador)
Vida_del_Enemigo = int(Vida_del_Enemigo)
Pociones_de_Vida = int(Pociones_de_Vida)
golpe_pesado = int(golpe_pesado)
rafaga_ligera = int(rafaga_ligera)
print("  --------  BIENVENIDO A LA ARENA  --------  ")

nombre_gladiador = input("ingrese el nombre del gladiador: ").strip().title()

while not nombre_gladiador.isalpha() or nombre_gladiador == "":
    print("ERROR:el nombre solo puede contener letras")
    nombre_gladiador = input("ingrese el nombre del gladiador: ").strip().title()

print("  =======  COMIENZA EL COMBATE  =======  ")

while turno_jugador == True and Vida_del_Gladiador > 0 and Vida_del_Enemigo > 0:
    print(f"vida de {nombre_gladiador}:{Vida_del_Gladiador}  |  vida del enemigo:{Vida_del_Enemigo}  |  pociones de vida:{Pociones_de_Vida}")
    eleccion_jugador=input("""
1)Ataque pesado
2)Rafaga veloz
3)Pocion de vida
""").strip()
    if eleccion_jugador.isdigit():
        eleccion_jugador = int(eleccion_jugador)
        if eleccion_jugador in (1,2,3):
            match eleccion_jugador:
                case 1:
                    if Vida_del_Enemigo > 20:
                        Vida_del_Enemigo-=golpe_pesado
                        print(f"> ¡Atacaste al enemigo por {golpe_pesado} puntos de daño!")
                        turno_jugador = False
                    elif Vida_del_Enemigo < 20:
                        golpe_crtico= golpe_pesado*1.5
                        golpe_crtico=float(golpe_crtico)
                        Vida_del_Enemigo-=golpe_crtico                   
                        print(f"> acertaste un golpe critico el daño fue {golpe_crtico}")
                        turno_jugador = False
                case 2:
                    for x in range(3):
                        Vida_del_Enemigo-=rafaga_ligera
                        print(f" > Golpe conectado por 5 de daño")
                    turno_jugador = False
                    
                case 3:
                    if Pociones_de_Vida > 0:
                        if Vida_del_Gladiador <= 70:
                            Vida_del_Gladiador+=30
                            Pociones_de_Vida-=1
                            print("recuperaste 30 puntos de vida")
                            turno_jugador = False
                        else:
                            print("tu salud es muy alta para curarte")
                            turno_jugador = False
                    else:
                        print("no te quedan pociones de vida")
                        turno_jugador = False
        else:
            print("su eleccion no puede ser distinta de 1,2 o 3")
    else:
        print("no puede contener letras o estar vacio")
    if turno_jugador == False and Vida_del_Enemigo > 0:
        Vida_del_Gladiador -= 12
        print("el enemigo te ataco por 12 puntos de daño")
        turno_jugador = True

if Vida_del_Gladiador <= 0:
    print("¡PERDISTE!tu vida se agoto")
if Vida_del_Enemigo <= 0:
    print("¡GANASTE! la vida de tu enemigo se agoto")
