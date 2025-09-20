# paso1 Definir el valor actual del euro y dolar con respecto al peso mexicano

tipo_cambio_eur_a_mxn = 23.70  # en caso de ser mas realista consumir informacion actualizada de una BDD o API
tipo_cambio_usd_a_mxn = 20.75

#paso2 solicitar al usuario el tipop de conversion (euro a mxn o dolar a mxn)

tipo_conversion = input("Ingrese la moneda origen para la conversion (EUR/USD):" )

#paso3 solicitar la ususario el monto a convertir

monto_a_convertir = float (input("Ingrese el monto a convertir: "))


#paso4 realizar la conversion utilizando el tipo de cambio correspondiente
#paso5 mostrar el resultado

if tipo_conversion.upper () == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print(" El resultado de la conversion de EUR a MXN es:" , resultado)

elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print(" El resultado de la conversion USD a MXN es:" , resultado)

else:
    print("No esta disponible este tipo de conversiuon actualmente")









