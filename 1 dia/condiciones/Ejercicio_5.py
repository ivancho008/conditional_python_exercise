edad = 30
ingresos_mensuales = 5000
gastos_mensuales = 2000
antiguedad_laboral = 3
historial_credito = 8
deudas_actuales = 1000
monto_solicitado = 15000


# -------- FASE 1: Filtro obligatorio --------

if edad < 18 or edad > 75 or historial_credito <= 3 or ingresos_mensuales <= 0:
    print("Crédito rechazado")
else:
    
    # -------- FASE 2: Capacidad de pago --------
    
    capacidad = ingresos_mensuales - gastos_mensuales
    
    if capacidad <= 0:
        print("Crédito rechazado")
    else:
        
        # -------- FASE 3: Nivel de riesgo --------
        
        ratio_deuda = deudas_actuales / ingresos_mensuales
        
        if ratio_deuda > 0.5:
            riesgo = "alto"
        elif 0.3 <= ratio_deuda <= 0.5:
            riesgo = "medio"
        else:
            riesgo = "bajo"
        
        
        # -------- FASE 4: Evaluación final --------
        
        if riesgo == "bajo" and historial_credito >= 9:
            print("Cliente preferencial - Crédito aprobado")
        
        elif (riesgo == "bajo" and 
              historial_credito >= 7 and 
              antiguedad_laboral >= 2 and 
              monto_solicitado <= capacidad * 10):
            
            print("Crédito aprobado")
        
        elif (riesgo == "medio" and 
              historial_credito >= 6 and 
              antiguedad_laboral >= 1):
            
            print("Crédito aprobado con condiciones")
        
        else:
            print("Crédito rechazado")
