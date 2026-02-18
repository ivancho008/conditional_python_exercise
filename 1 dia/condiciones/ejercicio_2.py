# Ejercicio 2: Sistema de evaluación de estudiante
# Practica con if anidados y elif

# Variables données
nota_final = 85
asistencia = 80

# Tu objetivo: Completar la lógica para determinar la situación del estudiante

#if anidados y else if(elif)

# Debes completar el código siguiendo esta lógica:

# 1. Si la nota final es mayor a 90:
#    - Si la asistencia es mayor a 90: "Excelente estudiante, aprobar con distinción"
#    - Sino si asistencia > 75: "Muy buen estudiante, aprueba bien"
#    - Sino: "Debe mejorar asistencia para aprobar"
# 2. Sino si nota final > 80:
#    - "Buena nota, apruebas el curso"
# 3. Sino si nota final > 70:
#    - "Aprobaste, pero puedes mejorar"
# 4. Sino si nota_final > 60:
#    - "Aprobación justificada, debes estudiar más"
# 5. Sino:
#    - "Reprobaste el curso"

# Escribe tu código aquí:



if nota_final > 90:
    if asistencia > 90:
        print("Excelente estudiante, aprobar con distinción")
    elif asistencia > 75:
        print("Muy buen estudiante, aprueba bien")
    else:
        print("Debe mejorar asistencia para aprobar")
elif nota_final > 80:
    print("Buena nota, apruebas el curso")
elif nota_final > 70:
    print("Aprobaste, pero puedes mejorar")
elif nota_final > 60:
    print ("Aprobación justificada, debes estudiar más")
else:
    print("reprobaste")                








# Pista: Revisa la indentación y los operadores de comparación
