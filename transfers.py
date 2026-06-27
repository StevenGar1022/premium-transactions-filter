#sistema para analizar y registrar transferencias bancarias
path = "transferencias_bancarias.csv"
new_path = "transferencias_bancarias_premium.csv"

#abrimos los archivos en un bloque try:
try:
    path = open(path,"r")
    new_file= open(new_path,"w")
except:
    print(f"Error al abrir el archivo: {path} o escribir en el archivo: {new_path}")
else:
    #leemos el contenido del archivo csv
    transferencias = path.readlines()
    #escribimos el encabezado del nuevo archivo csv para no generar error en el condicional del bucle
    new_file.write("Cuenta_origen,Monto\n")
    #generamos un bucle para iterar cada linea del archivo
    for transferencia in transferencias[1:]: #saltamos la primera línea del csv que contiene los encabezados.
        partes = transferencia.strip().split(",") #divide la linea usando coma como separador del csv
        #verificamos que la línea esté en el formato correcto
        if len(partes) == 4:
            count_origen = partes[0].strip() #strip elimina espacios en el nombre del archivo
            count_destino = partes[1].strip()
            amounts= partes[2].strip() 
            date = partes[3].strip()
            #convertimos el string a numero
            amount = int(amounts)
            #verificamos las transferencias premium (un monto especifico) para considerarla premium
            if amount >= 10000:
                #si se cumple la condición escribimos la tranferencia en el nuevo archivo
                new_file.write(f"{count_origen}, {amount}\n")

    #imprimos si se generó el archivo correctamente
    print(f"Archivo {new_path} generado correctamente con las transferencias premium.")
#cerramos ambos archivos
path.close()
new_file.close()
