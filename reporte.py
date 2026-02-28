import json

def guardar_reporte(reporte):
    with open("reporte.json", "w") as r:
        return json.dump(reporte, r, indent=4)

def json_report(reporte):
    report = {
        "IP Escaneada" : reporte['ip'],
        "Puertos Escaneados" : reporte['puertos_escaneados'],
        "Puertos Abiertos" : reporte['puertos_abiertos'],
        "Total de Puertos Abiertos" : len(reporte['puertos_abiertos'])
    }
    guardar_reporte(report)

def mostrar_report(reporte):
    print("\n========== REPORTE DE ESCANEO ===============")
    print(f"> IP ESCANEADA : {reporte['ip']}")
    print(f"> Puertos Escaneados : {reporte['puertos_escaneados']}")
    print(f"> Puertos Abiertos : {reporte['puertos_abiertos']}")
    print(f"> Total de Puertos Abiertos : {len(reporte['puertos_abiertos'])}")
    print("=================================================")