import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import calendar
from datetime import datetime

class GarminBulkPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Garmin Routine Planner")
        self.root.geometry("450x550")
        
        # --- Variables de Configuración ---
        self.anio = tk.StringVar(value="2026")
        self.mes = tk.StringVar(value="3")
        self.hora_inicio = tk.StringVar(value="19:00")
        self.duracion_seg = tk.StringVar(value="3600") # 1 hora por defecto
        self.calorias = tk.StringVar(value="496")
        
        # Checkbox para días de la semana
        self.dias_semana = {
            "Lunes": tk.BooleanVar(), "Martes": tk.BooleanVar(),
            "Miércoles": tk.BooleanVar(), "Jueves": tk.BooleanVar(),
            "Viernes": tk.BooleanVar(), "Sábado": tk.BooleanVar(),
            "Domingo": tk.BooleanVar()
        }

        self.setup_ui()

    def setup_ui(self):
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill="both", expand=True)

        # Selección de Período
        ttk.Label(frame, text="Año:").grid(row=0, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.anio, width=10).grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Mes:").grid(row=1, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.mes, width=10).grid(row=1, column=1, pady=5)

        # Selección de Días (Miércoles y Viernes por defecto según tu rutina)
        ttk.Label(frame, text="Repetir estos días:", font=('Helvetica', 10, 'bold')).grid(row=2, column=0, columnspan=2, pady=10)
        
        for i, (dia, var) in enumerate(self.dias_semana.items()):
            ttk.Checkbutton(frame, text=dia, variable=var).grid(row=3+i, column=0, columnspan=2, sticky="w")
            if dia in ["Miércoles", "Viernes"]: var.set(True) # Pre-seleccionados

        # Horario y Métricas
        ttk.Label(frame, text="Hora Inicio (HH:MM):").grid(row=10, column=0, pady=5, sticky="w")
        ttk.Entry(frame, textvariable=self.hora_inicio, width=10).grid(row=10, column=1)

        ttk.Label(frame, text="Calorías:").grid(row=11, column=0, pady=5, sticky="w")
        ttk.Entry(frame, textvariable=self.calorias, width=10).grid(row=11, column=1)

        # Botón Generar
        ttk.Button(frame, text="Generar Rutinas del Mes", command=self.generar_mes).grid(row=12, column=0, columnspan=2, pady=20)

    def obtener_dias_validos(self):
        # Mapeo de calendar (Lunes=0, Domingo=6)
        mapping = {"Lunes": 0, "Martes": 1, "Miércoles": 2, "Jueves": 3, "Viernes": 4, "Sábado": 5, "Domingo": 6}
        indices_activos = [mapping[dia] for dia, var in self.dias_semana.items() if var.get()]
        
        anio_int = int(self.anio.get())
        mes_int = int(self.mes.get())
        
        # Encontrar qué días del mes corresponden a los seleccionados
        c = calendar.Calendar()
        dias_validos = []
        for dia_mes in c.itermonthdays2(anio_int, mes_int):
            if dia_mes[0] != 0 and dia_mes[1] in indices_activos:
                dias_validos.append(dia_mes[0])
        return dias_validos

    def generar_mes(self):
        try:
            folder = filedialog.askdirectory(title="Carpeta de destino")
            if not folder: return

            dias_a_procesar = self.obtener_dias_validos()
            hora = self.hora_inicio.get()

            for d in dias_a_procesar:
                fecha_str = f"{self.anio.get()}-{int(self.mes.get()):02d}-{d:02d}"
                nombre_arch = os.path.join(folder, f"entrenamiento_{fecha_str}.tcx")
                
                with open(nombre_arch, "w", encoding="utf-8") as f:
                    # Usamos la estructura TCX que Garmin ya te validó
                    f.write(self.get_tcx_content(fecha_str, hora))

            messagebox.showinfo("Éxito", f"Se generaron {len(dias_a_procesar)} archivos para el mes {self.mes.get()}.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def get_tcx_content(self, fecha, hora):
        return f"""<?xml version="1.0" encoding="UTF-8"?>
<TrainingCenterDatabase xmlns="http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2">
  <Activities>
    <Activity Sport="Other">
      <Id>{fecha}T{hora}:00.000Z</Id>
      <Lap StartTime="{fecha}T{hora}:00.000Z">
        <TotalTimeSeconds>{self.duracion_seg.get()}</TotalTimeSeconds>
        <DistanceMeters>0.0</DistanceMeters>
        <Calories>{self.calorias.get()}</Calories>
        <Intensity>Active</Intensity>
        <TriggerMethod>Manual</TriggerMethod>
      </Lap>
    </Activity>
  </Activities>
</TrainingCenterDatabase>"""

if __name__ == "__main__":
    root = tk.Tk()
    app = GarminBulkPlanner(root)
    root.mainloop()