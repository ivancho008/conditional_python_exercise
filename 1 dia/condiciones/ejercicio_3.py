# Ejercicio 3: Sistema de aprobación de crédito bancario
# Nivel avanzado: Requires más lógica y múltiples condiciones



# Tu objetivo: Determinar si el crédito es aprobado o no

#hint:piensa en la capacidad de pago (ingreso - deudas), el historial crediticio, 
# y la relación entre el monto y el ingreso

# Lógica a implementar:
# 1. Si la edad está entre 18 y 70 años:
#    - Si el ingreso mensual > 3000:
#        - Si historial_credito >= 7:
#            - Si (ingreso_mensual - deudas_actuales) >= ingreso_mensual * 0.5:
#                - Si monto_solicitado <= ingreso_mensual * 10:
#                    - "Crédito aprobado con excelente perfil"
#                - Sino si monto_solicitado <= ingreso_mensual * 15:
#                    - "Crédito aprobado, pero con monto reducido"
#                - Sino:
#                    - "Monto solicitado muy alto para su ingreso"
#            - Sino:
#                - "Sus deudas son muy altas respecto a su ingreso"
#        - Sino si historial_credito >= 5:
#            - Si (ingreso_mensual - deudas_actuales) >= ingreso_mensual * 0.4:
#                - "Crédito aprobado con requisitos mínimos"
#            - Sino:
#                - "Sus deudas son muy altas respecto a su ingreso"
#        - Sino:
#            - "Historial crediticio insuficiente"
#    - Sino si ingreso_mensual > 2000:
#        - Si historial_credito >= 8:
#            - "Crédito aprobado, pero con interés mayor"
#        - Sino:
#            - "Ingreso insuficiente para el monto solicitado"
#    - Sino:
#        - "Ingreso mensual muy bajo para aprobar crédito"
# 2. Sino si edad < 18:
#    - "No puede solicitar crédito, es menor de edad"
# 3. Sino:
#    - "No puede solicitar crédito, excede la edad máxima"

# Pista: Calcula la capacidad de pago como: ingreso_mensual - deudas_actuales
# Pista 2: Considera el ratio: monto_solicitado / ingreso_mensual

# Escribe tu código aquí:
