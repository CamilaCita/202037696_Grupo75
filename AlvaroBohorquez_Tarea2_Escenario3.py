# ESCENARIO 3: Copie exactamente este bloque para auditor
import time
monitoreo = 1
nivel = 5
while monitoreo:
    if nivel == 0 or nivel == 100:
       print("ERROR: Falla de lectura del sensor")     
       monitoreo = False
    elif nivel < 15:
        print("Control: Bomba encendida - Nivel bajo")
        nivel += 5
        time.sleep(2)    
    elif nivel >= 15 and nivel <= 85:
        print("Control: Operación hidráulica normal")
        nivel += 2
        time.sleep(2)
    else:       
        print("Control: Bomba apagada - Tanque lleno")
        nivel -= 40
        time.sleep(2)
