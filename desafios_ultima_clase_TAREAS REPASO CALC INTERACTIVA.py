# Calculadora interactiva usando while - continue
 # El programa se repite.... hasta que el user elije la opción 6 o sea /Salir/

while True:
    # Mostramos el menu inicial
    print("\n--- CALCULADORA ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Salir") #aqui saldriamos del while

    # Pedimos al usuario que elija una opción
    opciones = input("Elige una opción (1-6): , OJO La op 6 es de Salida :,")

    # Si el usuario elije salir, rompemos el bucle....
    if opciones == "6":
        print("Saliendo...fin del prog... gracias por elegirnos")
        break

    # Validar que la opción esté entre 1 y 5
    if opciones not in ["1", "2", "3", "4", "5"]:
        print("Opción no válida. Inténtalo de nuevo.")
        continue  # Volvemos al menú principal

# Pedimos los dos num al user
# OJO usamos la op float necesitamos sea exacto en los decimales sino usamos int (enteros)
    num1 = float(input("Ingrese  primer número: "))
    num2 = float(input("Ingrese  segundo número: "))

    # Op 1 Sumar
    if opciones == "1":
        print('Se eligio la opcion SUMA')
        resultado = num1 + num2
        print(f" EL Resultado es : {num1} + {num2} = {resultado}")

    # Op 2 Seria resta
    elif opciones == "2":
        print('Se eligio la opcion RESTA')
        resultado = num1 - num2
        print(f"El Resultado es: {num1} - {num2} = {resultado}")

    # Op 3 es Multip
    elif opciones == "3":
        print('Se eligio la opcion MULTIPLICACION')
        resultado = num1 * num2
        print(f" El Resultado es: {num1} * {num2} = {resultado}")

    # Op 4 Es Dividir
    elif opciones == "4":
        print('Se eligio la opcion DIVISION')
        # Validamos que el segundo num no sea cero
        if num2 == 0:
            print("Error: No se puede dividir entre cero..... ERROR")
            continue  # Volvemos al menú principal
        resultado = num1 / num2
        print(f" El Resultado es : {num1} / {num2} = {resultado}")

    # Op 5 es Potencia
    elif opciones == "5":
        print('Se eligio la opcion POTENCIA')
        resultado = num1 ** num2
        print(f"El Resultado es: {num1} ^ {num2} = {resultado}")
        
        
        
        
        