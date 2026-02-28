from escaner import scanner_threads
from reporte import json_report,mostrar_report

print("========== ESCANER DE IP'S  ============")
while True:
    opcion=input("1.ESCANEAR\n2.SALIR\nIngrese la opcion → ").lower().strip()
    if opcion == "1" or opcion == "escanear":
        ip=input("INGRESE LA DIRECCIÓN IP:\n→ ")
        try:
            inicio=int(input("INGRESE EL RANGO MINIMO DEL MAPEO:\n(recomendado = 1)\n→ "))
            fin=int(input("INGRESE EL RANGO MAXIMO DEL MAPEO:\n(recomendado = 2048)\n→ "))
        except ValueError:
            print("ingresar un dato numerico valido!")
            continue

        r=scanner_threads(ip,inicio,fin)

        report = {
            "ip" : ip,
            "puertos_escaneados" : f"{inicio} - {fin}",
            "puertos_abiertos" : r,
            "puertos_totales" : fin - inicio + 1
        }

        json_report(report)
        mostrar_report(report)

    elif opcion == "2" or opcion == "salir":
        print("saliendo...")
        break

    else:
        print("Ingresar Un dato Valido")
        continue