def menu():
    menu='''
    Bienvenido al convertidor de monenda
    ingrese la opcion de moneda a elegir

    1.Dolares
    2.Euros
    3.Dolar canadiense
    4.Franco suizo
    5.Libra estrelina 
    6.salir
    '''
    return menu

while True:
    print(menu()) 
    opcion=input('ingrese opcion a elegir:')
    if opcion == '1':
        pesos=float(input('ingrese cantidad de pesos a convertir:'))
        tasa_dolar=3300
        conversion_dolar=pesos*tasa_dolar
        print(f'la conversion de pesos a dolares es: {conversion_dolar}')
    elif opcion == '2':
        pesos=float(input('ingrese cantidad de pesos a convertir:')) 
        tasa_euro=3763.00
        conversion_euro=pesos*tasa_euro
        print(f'la conversion de pesos a euros es: {conversion_euro}')
    elif opcion == '3':
        pesos=float(input('ingrese cantidad de pesos a convertir:'))
        tasa_dolar_canadiense=2323.00
        conversion_dolar_canadiense=pesos*tasa_dolar_canadiense
        print(f'la conversion de pesos a dolar canadiense es: {conversion_dolar_canadiense}')
    elif opcion == '4':
        pesos=float(input('ingrese cantidad de pesos a convertir:'))
        tasa_franco_suizo=4070.00
        conversion_franco_suizo=pesos*tasa_franco_suizo
        print(f'la conversion de pesos a franco suizo es: {conversion_franco_suizo}')
    elif opcion == '5':
        pesos=float(input('ingrese cantidad de pesos a convertir:'))
        tasa_libra_estrelina=4420.00
        conversion_libra_estrelina=pesos*tasa_libra_estrelina
        print(f'la conversion de pesos a libra estrelina es: {conversion_libra_estrelina}')
    elif opcion == '6':
        print('gracias por usar el convertidor de monedas')
        break