#capital_colegio = 20000
#ingresos_gastados_pc = 10000
#ingresos_gastados_educacion = 15000

total_gastado = ingresos_gastados_pc + ingresos_gastados_educacion

if total_gastado > capital_colegio:
    print("La rectora es corrupta y está gastando más de lo que tiene el colegio")
elif total_gastado < capital_colegio:
    print("La rectora está administrando correctamente el dinero")
else:
    print("La rectora gastó exactamente todo el capital")
