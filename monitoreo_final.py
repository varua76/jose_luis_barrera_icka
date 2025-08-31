import tkinter as tk
from tkinter import ttk
import psutil
import socket

# Lista de servidores
servidores_windows = [
    {"ip": "192.168.1.10", "nombre": "Windows 1"},
    {"ip": "192.168.1.11", "nombre": "Windows 2"},
]

servidores_linux = [
    {"ip": "192.168.1.20", "nombre": "Linux 1"},
    {"ip": "192.168.1.21", "nombre": "Linux 2"},
]

# Función para verificar si un servidor responde
def verificar_servidor(ip, puerto=22, timeout=2):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        s.connect((ip, puerto))
        s.close()
        return True
    except:
        return False

# Actualizar recursos de la PC local
def actualizar_local():
    uso_cpu = psutil.cpu_percent(interval=1)
    uso_ram = psutil.virtual_memory().percent

    prog_cpu['value'] = uso_cpu
    prog_ram['value'] = uso_ram
    lbl_cpu.config(text=f"CPU: {uso_cpu}%")
    lbl_ram.config(text=f"RAM: {uso_ram}%")

    root.after(2000, actualizar_local)

# Actualizar servidores
def actualizar_servidores():
    for i, srv in enumerate(servidores_windows):
        disponible = verificar_servidor(srv["ip"])
        estado = " Disponible" if disponible else " No disponible"
        lbl_win[i].config(text=f"{srv['nombre']} ({srv['ip']}): {estado}")

    for i, srv in enumerate(servidores_linux):
        disponible = verificar_servidor(srv["ip"])
        estado = " Disponible" if disponible else " No disponible"
        lbl_linux[i].config(text=f"{srv['nombre']} ({srv['ip']}): {estado}")

    root.after(5000, actualizar_servidores)

# --- Interfaz gráfica ---
root = tk.Tk()
root.title("Monitoreo de Recursos")
root.geometry("550x500")
root.resizable(False, False)
root.configure(bg="#f0f0f0")

# Título principal
titulo = tk.Label(root, text="MONITOREO DE RECURSOS", font=("Arial", 16, "bold"), bg="#f0f0f0")
titulo.pack(pady=10)

# Frame PC Local
frame_pc = tk.LabelFrame(root, text="Mi PC", font=("Arial", 12, "bold"), bg="#d9edf7", fg="#31708f", padx=10, pady=10)
frame_pc.pack(fill="x", padx=20, pady=10)

lbl_cpu = tk.Label(frame_pc, text="CPU: ", font=("Arial", 12), bg="#d9edf7")
lbl_cpu.pack(anchor="w", pady=2)

prog_cpu = ttk.Progressbar(frame_pc, length=300, maximum=100)
prog_cpu.pack(pady=2)

lbl_ram = tk.Label(frame_pc, text="RAM: ", font=("Arial", 12), bg="#d9edf7")
lbl_ram.pack(anchor="w", pady=2)

prog_ram = ttk.Progressbar(frame_pc, length=300, maximum=100)
prog_ram.pack(pady=2)

# Frame Servidores Windows
frame_win = tk.LabelFrame(root, text="Servidores Windows", font=("Arial", 12, "bold"), bg="#fcf8e3", fg="#8a6d3b", padx=10, pady=10)
frame_win.pack(fill="x", padx=20, pady=10)

lbl_win = []
for srv in servidores_windows:
    lbl = tk.Label(frame_win, text=f"{srv['nombre']} ({srv['ip']}): Cargando...", font=("Arial", 12), bg="#fcf8e3")
    lbl.pack(anchor="w", pady=2)
    lbl_win.append(lbl)

# Frame Servidores Linux
frame_linux = tk.LabelFrame(root, text="Servidores Linux", font=("Arial", 12, "bold"), bg="#dff0d8", fg="#3c763d", padx=10, pady=10)
frame_linux.pack(fill="x", padx=20, pady=10)

lbl_linux = []
for srv in servidores_linux:
    lbl = tk.Label(frame_linux, text=f"{srv['nombre']} ({srv['ip']}): Cargando...", font=("Arial", 12), bg="#dff0d8")
    lbl.pack(anchor="w", pady=2)
    lbl_linux.append(lbl)

# actualizaciones
actualizar_local()
actualizar_servidores()

root.mainloop()
