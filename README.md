# 🔍 Escáner de Puertos / Port Scanner

> A fast multithreaded port scanner built with Python | Escáner de puertos multihilo rápido hecho con Python

---

## 🇪🇸 Español

### 📋 Descripción
Escáner de puertos de consola desarrollado en Python. Utiliza multithreading con `ThreadPoolExecutor` para escanear hasta 50 puertos simultáneamente, detectar puertos abiertos en cualquier IP y generar un reporte en JSON. Inspirado en herramientas reales de reconocimiento de redes usadas en ciberseguridad.

### ⚙️ Tecnologías usadas
- **Python 3**
- **socket** — para las conexiones de red
- **concurrent.futures (ThreadPoolExecutor)** — para escaneo multihilo
- **JSON** — para guardar el reporte

### 🚀 Cómo instalarlo y usarlo

**1. Cloná el repositorio:**
```bash
git clone https://github.com/luninpotrer-png/port-scanner.git
cd port-scanner
```

**2. Ejecutá el programa:**
```bash
python main.py
```

**3. Menú principal:**
```
1. Escanear
2. Salir
```

**4. Ingresá los datos:**
```
IP: 127.0.0.1 (tu propia máquina)
Rango mínimo: 1
Rango máximo: 1024
```

### 📊 Ejemplo de reporte generado
```json
{
    "IP Escaneada": "192.168.1.1",
    "Puertos Escaneados": "1 - 10000",
    "Puertos Abiertos": [53, 80, 443],
    "Total de Puertos Abiertos": 3
}
```

### ⚡ Rendimiento
Usa 50 hilos simultáneos lo que hace el escaneo significativamente más rápido que un escáner secuencial tradicional.

### ⚠️ Uso legal
Este escáner está diseñado para uso en redes propias o con autorización explícita. Úsalo siempre de forma ética y legal.

### 👨‍💻 Sobre el autor
Soy Owen, estudiante de Ingeniería Informática en Perú, autodidacta apasionado por la programación y la ciberseguridad. Este es mi cuarto proyecto personal, el primero que toca redes reales usando sockets y multithreading. Actualmente entrenando en TryHackMe con enfoque en análisis forense y seguridad defensiva.

---

## 🇬🇧 English

### 📋 Description
A console-based port scanner built with Python. Uses multithreading with `ThreadPoolExecutor` to scan up to 50 ports simultaneously, detect open ports on any IP, and generate a JSON report. Inspired by real network reconnaissance tools used in cybersecurity.

### ⚙️ Technologies used
- **Python 3**
- **socket** — for network connections
- **concurrent.futures (ThreadPoolExecutor)** — for multithreaded scanning
- **JSON** — for saving the report

### 🚀 How to install and use

**1. Clone the repository:**
```bash
git clone https://github.com/luninpotrer-png/port-scanner.git
cd port-scanner
```

**2. Run the program:**
```bash
python main.py
```

**3. Main menu:**
```
1. Scan
2. Exit
```

**4. Enter the data:**
```
IP: 127.0.0.1 (your own machine)
Min range: 1
Max range: 1024
```

### 📊 Sample generated report
```json
{
    "IP Scanned": "192.168.1.1",
    "Ports Scanned": "1 - 10000",
    "Open Ports": [53, 80, 443],
    "Total Open Ports": 3
}
```

### ⚡ Performance
Uses 50 simultaneous threads making the scan significantly faster than a traditional sequential scanner.

### ⚠️ Legal use
This scanner is designed for use on your own networks or with explicit authorization. Always use it ethically and legally.

### 👨‍💻 About the author
I'm Owen, a Computer Engineering student from Peru, self-taught and passionate about programming and cybersecurity. This is my fourth personal project, the first one that touches real networks using sockets and multithreading. Currently training on TryHackMe with a focus on digital forensics and defensive security.

---

> ⚠️ **Importante / Important:** Agrega `reporte.json` al `.gitignore` antes de subir / Add `reporte.json` to `.gitignore` before pushing

> ⭐ Si te gustó el proyecto no olvides dejar una estrella / If you liked the project don't forget to leave a star!