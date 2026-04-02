import time
energia = 100 
tiempo = 12 
cerraduras_abiertas = 0 
alarma = False 
codigo_parcial = "" 
forzar_seguidas = 0
hackeo_panel=0


nombre_agente= input("ingrese su nombre de agente: ").strip().title()
while not nombre_agente.replace(" ","").isalpha() or nombre_agente == "":
    print("el nombre del agente no puede contener numeros o estar vacio")
    nombre_agente= input("ingrese su nombre de agente: ").strip().title()

print(f"Bienvenido agente {nombre_agente}, su mision sera desbloquear las 3 cerraduras de la boveda,¡Buena suerte!")
time.sleep(3)
print("ten cuidado si la alarma esta activa no podras desactivar cerraduras forzandolas")
time.sleep(3)


while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    print(f"Energia restante:{energia}  Tiempo restante:{tiempo}  cerraduras abiertas:{cerraduras_abiertas}")
    menu=input("""
1)Forzar cerradura
-20 energia -2 tiempo
2)Hackear panel
-10 energia -3 tiempo
3)Descansar
+15 energia -1 tiempo

""").strip()
        
    if menu.isdigit():
        menu=int(menu)
        if menu in(1,2,3):
            match menu:
                case 1:
                    if alarma == True:
                        print("no puedes forzar cerraduras con la alarma encendida")
                        continue

                    if energia < 80:
                        import random
                        alarma_energia_baja = random.randint(1,3)
                        riesgo_de_alarma = input("""riesgo de alarma por energia baja elija un numero para evitar la alarma
1
2
3
 """).strip()
                        while not riesgo_de_alarma.isdigit():
                            print("error, solo puede ingresar numeros")
                            riesgo_de_alarma=input("elija 1,2 o 3")

                        riesgo_de_alarma=int(riesgo_de_alarma)

                        if riesgo_de_alarma in (1,2,3):
                            if alarma_energia_baja == riesgo_de_alarma:
                                print("acertaste el numero la alarma permanece apagada")
                            else:
                                print("¡Oh no! la alarma se activo")
                                alarma = True
                        else:
                            print("solo puede ingresar 1,2 o 3")
                            riesgo_de_alarma=input("")
                    if forzar_seguidas < 2 and alarma == False:
                        cerraduras_abiertas+=1
                        energia-=20
                        tiempo-=2
                        forzar_seguidas+=1
                        print(f"cerradura abierta,¡Sigue asi agente {nombre_agente}!")

                    elif forzar_seguidas >= 3:
                        energia-=20
                        tiempo-=2
                        alarma=True
                        print("¡Oh no!, la cerradura se trabo y eso disparo la alarma")
                case 2:
                    energia-=10
                    tiempo-=3
                    if hackeo_panel == 0:
                        for x in range(4):
                            print(f"hackeando panel...")
                            if x == 0:
                                codigo_parcial="A"
                                print(f"{codigo_parcial}")
                            elif x == 1:
                                codigo_parcial="AP"
                                print(f"{codigo_parcial}")
                            elif x == 2 :
                                codigo_parcial="APA"
                                print(f"{codigo_parcial}")
                            elif x == 3 :
                                codigo_parcial="APAG"
                                print(f"{codigo_parcial}")
                            time.sleep(1)
                        hackeo_panel=1
                    else:

                        for x in range(4,8):

                            print(f"hackeando panel...")

                            if x == 4 :
                                codigo_parcial="APAGA"
                                print(f"{codigo_parcial}")
                            elif x == 5 :
                                codigo_parcial="APAGAN"
                                print(f"{codigo_parcial}")
                            elif x == 6 :
                                codigo_parcial="APAGAND"
                                print(f"{codigo_parcial}")
                            else:
                                x == 7
                                codigo_parcial="APAGANDO"
                                print(f"{codigo_parcial}")
                            time.sleep(1)
                        hackeo_panel=0

                    forzar_seguidas=0
                    
                    if len(codigo_parcial) == 8:
                        cerraduras_abiertas+=1
                        x=0
                        print("cerradura abierta")
                    else:
                        print("hackeo no completado, intente nuevamente")
                        time.sleep(1)
                case 3:
                    forzar_seguidas=0
                    if alarma == False:
                        if energia <= 85:
                            energia += 15
                            tiempo -= 1
                            print("se recargo su energia")
                        elif energia >= 90:
                            print("no puedes cargar energia todavia")
                    else:
                        energia-=10
                        print("la alarma esta encendida no puedes descansar")
                    
                    

                        
        else:
            print("ERROR:solo puede elegir 1,2 o 3")

    else:
        print("ERROR:solo puede elegir 1,2 o 3")
    if cerraduras_abiertas == 3:
        print("conseguiste abrir la boveda y ahora la informacion es nuestra")
        time.sleep(2)
        print("¡FELICIDADES GANASTE!")

    if alarma == True and tiempo <= 3 :
        energia=0
        tiempo=0
        print("la alarma bloqueo la boveda, fuiste capturado")
        time.sleep(2)
        print("PERDISTE")
    if tiempo <= 0 or energia <= 0:
        print("¡Oh no! fuiste capturado antes de abrir la boveda")
        time.sleep(2)
        print("PERDISTE")

        
    