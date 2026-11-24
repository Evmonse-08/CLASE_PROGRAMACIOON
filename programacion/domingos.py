def es_bisiesto(año):
    return (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0)

def dias_del_mes(mes, año):
    if mes == 2:
        if es_bisiesto(año):
            return 29
        else:
            return 28
    elif mes in [4, 6, 9, 11]:
        return 30
    else:
        return 31

dia_semana = 0   
contador = 0

for año in range(1900, 2001):
    for mes in range(1, 13):
        for dia in range(1, dias_del_mes(mes, año) + 1):
           
            if año >= 1901 and dia == 1 and dia_semana == 6:
                contador += 1
                
            dia_semana = (dia_semana + 1) % 7

print(contador)