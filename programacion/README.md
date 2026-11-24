# Actividad(Domingos)
## El 1 de enero de 1900 fue lunes.
Septiembre, abril, junio y noviembre tienen treinta días.
Todos los demás tienen treinta y uno, excepto febrero, que tiene veintiocho, llueva o haga sol.
Y en los años bisiestos, veintinueve.
Un año bisiesto ocurre en cualquier año divisible por 4, pero no en un siglo a menos que sea divisible por 400.
¿Cuántos domingos cayeron en primer día de mes durante el siglo XX (del 1 de enero de 1901 al 31 de diciembre de 2000)? 

## CODIGO
Mi codigo primeero separa los años por bisiestos (367dias). 
Luegodice cuántos días tiene un mes, según el mes y el año que le
des. Necesita el año porque febrero cambia: tiene 29 días si el
año es bisiesto y 28 si no.
Separa los meses por los los que tiene 30 dias dependiendo su numero de orden, en caso de ser febrero ve si es bisiesto o no y si no es ninguno de los anteriores, entonces tiene 31 dias.
Despues simula el calendario día por día, desde el 1 de enero de 1900 hasta el 31 de diciembre de 2000, usando tres ciclos for anidados (año, mes y día).
La variable dia_semana lleva el día actual con números del 0 (lunes) al 6 (domingo), y avanza una posición cada día, volviendo a 0 después del domingo.
En cada día se revisa si es el primer día del mes, si es domingo y si el año es 1901 o posterior; si se cumplen las tres, el contador suma uno.
Y por ultmi imprime el resultado 