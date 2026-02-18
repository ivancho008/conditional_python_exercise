ingresos_mensuales = 9000
imngresos_mensuales_gastados=3000

#if anidados y else if(elif) 

if ingresos_mensuales > 4000:
    if ingresos_mensuales - imngresos_mensuales_gastados < 0:
        print("Los ingresos mensuales estan por debajo") 
    elif ingresos_mensuales - imngresos_mensuales_gastados > 4000:
        print ("estas bien de gastos mensuales")
    else:
 
        
     print("estas gastando demasiado vamos a determinar si te alcanza")      
elif ingresos_mensuales >5000:
    print ("estas bien en colombia")
elif ingresos_mensuales > 1000:
    print("estas bien en ingresos para argentina")
elif ingresos_mensuales > 500:
    print("estas bien en ingresos para venezuela")
else:
    print("eres pobre")               