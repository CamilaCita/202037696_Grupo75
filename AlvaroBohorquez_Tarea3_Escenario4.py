# ESCENARIO 4 - Alvaro Ferney Bohorquez
power_sdm={
    "0x00":{"Phase":" L1","data_format":" Float32","Alarm_Threshold":" 250"},
    "0x02":{"Phase":" L2","data_format":" Float32","Alarm_Threshold":" 250"},
    "0x06":{"Phase":" L1","data_format":" Float32","Alarm_Threshold":" 100"},
    "0x46":{"Phase":" System","data_format": " Float32","Alarm_Threshold":" 52"}
}
power_sdm["0x00"]["Unit"] = "Voltio"
power_sdm["0x02"]["Unit"] = "Voltio"
power_sdm["0x06"]["Unit"] = "Amperio"
power_sdm["0x46"]["Unit"] = "Hertz"

ciclos = int(input("Cuantos registros desea consultar: "))

for i in range(ciclos):
    consulta = str(input("Ingrese direccion hexadecimal del registro que desea consultar: "))
    registro = power_sdm.get(consulta)

    if registro != None:
        print(f"Registro {consulta}")    
        for campo, valor in registro.items():
            print(f"    {campo}: {valor}")
    else:
            print("    Registro invalido")







#for direccion, datos in power_sdm.items():
#    print(f"Registro {direccion}")
#    for campo, valor  in datos.items():
#        print(f"    {campo}:{valor}")
   

#consulta = str(input("Ingrese direccion hexadecimal del registro que desea consultar: "))
#print(power_sdm.get(consulta))
#print(power_sdm)
#print(power_sdm["0x02"])
#print(power_sdm["0x00"]["Phase"])
