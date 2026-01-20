#Inicio del programa
 
 
#Titulo del programa
print("INSPECCIONES MARITIMAS NEPTUNO")
print("***********************************************")
print("Sistema de cobro de Servicio de Inspecciòn - Elaborado por: David Thompson")
 
#Definición de variables
codNavio=0
costo=0
tasa=0
monto=0
navio=0
 
#Captura de valores
print("")
print("Seleccione el Tipo de Navio a Inspeccionar ")
print("========================================")
print("C - Carguero ")
print("R - Crucero")
print("Y - Yate")
print("B - Buque")
print("=========================================")
codNavio= (input("especifique aqui: ")).upper()
print("")
costo= float(input("Indroduzca el costo del Navio: "))
 
#Calculos y procesos
if codNavio =="C" or costo>=2000:
    tasa=0.06
    navio="Carguero"
elif codNavio =="R":
    tasa=0.12
    navio="Crucero"
elif codNavio =="Y":
    tasa= 0.09
    navio ="yate"  
elif codNavio =="B":
    tasa= 0.15
    navio="Buque"
else:
    tasa=0.25
    navio="Especial"
 
monto= costo *(1+tasa)
 
#Retorno de Resultados
print("=============================")
print(f"EL tipo de navio evaluado es {navio}, y el costo del servicio es de {monto:.2f}")
print("=============================")
print("")
#Fin del Programa
print("FIN DEL PROGRAMA")
 