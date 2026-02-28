import socket

def scaner_puerto(ip, puerto):
    s = socket.socket()
    s.settimeout(0.5)
    resultado = s.connect_ex((ip, puerto))
    s.close()
    if resultado == 0:
        return True
    else:
        return False

def scanner_threads(ip,inicio,fin):
    from concurrent.futures import ThreadPoolExecutor

    def chequear_puertos(puerto):
        if scaner_puerto(ip,puerto):
            return puerto
        else:
            return None

    lista_puertos = []
    with ThreadPoolExecutor(max_workers=50) as executor:
        resultado = executor.map(chequear_puertos,range(inicio, fin + 1))
        lista_puertos = [p for p in resultado if p is not None]
    return lista_puertos







