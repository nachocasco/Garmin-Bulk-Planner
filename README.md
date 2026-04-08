# Garmin-Bulk-Planner
Herramienta Open Source desarrollada en Python para la creación de actividades Garmin compatibles (TCX). Ideal para atletas de Trail y MTB que buscan automatizar su registro de fuerza.
# Garmin Bulk Routine Planner 🏃‍♂️🏋️‍♀️

**Garmin Bulk Routine Planner** es una herramienta de escritorio diseñada para atletas que desean automatizar la carga de sus entrenamientos de fuerza o actividades manuales en Garmin Connect. 

Si entrenás de forma fija (ej. Miércoles y Viernes) y estás cansado de cargar cada sesión una por una en la web de Garmin, esta app genera todos los archivos del mes en segundos.

## ✨ Características
* **Generación Masiva:** Crea archivos `.tcx` para todo un mes basándose en días de la semana específicos.
* **Privacidad Total:** La app funciona 100% offline. No requiere tus credenciales de Garmin.
* **Personalización:** Ajustá el horario, las calorías y la duración de tus sesiones.
* [cite_start]**Formato Estándar:** Genera archivos compatibles con el esquema oficial de Garmin[cite: 3].

## 🚀 Cómo empezar

### Instalación
1. Descargá el instalador `GarminBulkPlanner_Setup.exe` desde la sección [Releases](../../releases).
2. Seguí los pasos del instalador en Windows.

### Uso
1. Abrí la aplicación.
2. Seleccioná el **Año**, **Mes** y los **Días** que realizás tu rutina.
3. [cite_start]Configurá el horario de inicio, las calorías (ej. 496 kcal) y la duración (ej. 4200 seg)[cite: 3].
4. Hacé clic en **Generar Rutinas del Mes** y elegí una carpeta.
5. Subí los archivos generados a [Garmin Connect Import](https://connect.garmin.com/modern/import-data).

## 🛠️ Desarrollo (Para programadores)
Si querés ejecutar el código fuente o contribuir:
1. Cloná el repo: `git clone https://github.com/tu-usuario/garmin-bulk-planner.git`
2. Instalá dependencias: `pip install tkinter` (viene por defecto en la mayoría de las instalaciones).
3. Ejecutá: `python main.py`

## ☕ Donaciones
Este software fue desarrollado para resolver un problema personal y lo comparto de forma gratuita. Si te ahorró tiempo y querés apoyar el proyecto, podés invitarme un café:

[![Invitame un café en cafecito.app](https://cdn.cafecito.app/imgs/buttons/button_1.svg)](https://cafecito.app/nachocasco)

Toda contribución ayuda a mantener el desarrollo y agregar nuevas funciones. ¡Gracias!

## ⚖️ Licencia
Este proyecto está bajo la Licencia MIT. [cite_start]No está afiliado ni respaldado por Garmin Ltd.
