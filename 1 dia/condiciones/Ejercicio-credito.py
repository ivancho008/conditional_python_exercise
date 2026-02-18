edad = 40
ingresos_mensuales = 6000
gastos_mensuales = 2500
antiguedad_laboral = 1
historial_credito = 6
deudas_actuales = 2000
monto_solicitado = 10000
tipo_empleo = "temporal"   # Puede ser "temporal" o "permanente"

if edad <18 or edad >=70 or historial_credito <= 4 or ingresos_mensuales <= 0:
    print("excede el limite de edad")
else: 
    capacidad = ingresos_mensuales - gastos_mensuales
    
    if capacidad <=0:
        print("rechazar credito")
    else:    
    
        ratio_deuda = deudas_actuales / ingresos_mensuales
    
        if ratio_deuda >= 0.6:
            riesgo = "alto"
        elif 0.4 <= ratio_deuda <= 0.6:
            riesgo = "medio"
        elif ratio_deuda <0.4:
            riesgo = "bajo"
    
        if riesgo == "bajo" and historial_credito >= 8:
            print("Cliente preferencial - Crédito aprobado")
        elif riesgo == "bajo" and historial_credito >=6 and antiguedad_laboral >=2 and tipo_empleo == "permanente":
            print("Crédito aprobado")
        elif riesgo == "medio" and historial_credito >=6 and antiguedad_laboral >=1 and tipo_empleo == "permanente":
            print("Crédito aprobado con condiciones")
        elif tipo_empleo == "temporal" and riesgo == "medio":
            print("Crédito aprobado con condiciones limitadas")
        else:
            print("Crédito rechazado")
  

                











#Edad entre 18 y 70 años.

#Historial_credito > 4

#Ingresos_mensuales > 0