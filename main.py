"""Sistema unificado de control y telemetría industrial - Grupo 75.
Curso: Lenguajes Interpretados 202037696 - UNAD.
Integrantes:
- Laura Camila Cita (Líder de Integración): T2-E1, T3-E3
- Jorge Andrés Aldana Holguín (Redactor Técnico): T2-E5, T3-E2
- Álvaro Ferney Bohórquez (Auditor PEP 8): T2-E3, T3-E4
- Andrés González (Revisor de Calidad): T2-E4, T3-E1
"""

MAX_CICLOS_CONTROL: int = 10
MAX_CONSULTAS: int = 3
MAX_LONGITUD_ENTRADA: int = 20


# =======================================================================
# MÓDULOS DE LÓGICA DE CONTROL (TAREA 2)
# =======================================================================

def ejecutar_autoclave_camila(temperatura: float = 129.0) -> None:
    """T2-E1: Control de temperatura en autoclave (Sensor MAX31855)."""
    print("\n--- [Laura Camila Cita] T2-E1: Autoclave MAX31855 ---")
    sistema_activo: bool = True
    ciclo: int = 0

    while sistema_activo and ciclo < MAX_CICLOS_CONTROL:
        ciclo += 1
        if temperatura > 130.0:
            print(f"Ciclo {ciclo:02d} | ALERTA CRÍTICA: {temperatura:.2f} °C.")
            sistema_activo = False
        elif temperatura < 115.0:
            print(f"Ciclo {ciclo:02d} | {temperatura:.2f} °C - Calentando.")
            temperatura += 0.5
        elif 115.0 <= temperatura <= 121.0:
            print(f"Ciclo {ciclo:02d} | {temperatura:.2f} °C - Esterilización.")
            temperatura -= 0.1
        else:
            print(f"Ciclo {ciclo:02d} | {temperatura:.2f} °C - Enfriamiento.")
            temperatura -= 1.5


def ejecutar_bombeo_alvaro(nivel: int = 12) -> None:
    """T2-E3: Sistema de bombeo hidroeléctrico (Sensor Microsonic)."""
    print("\n--- [Álvaro Bohórquez] T2-E3: Bombeo Microsonic ---")
    if not 0 <= nivel <= 100:
        print("ERROR: Nivel fuera de rango del sensor (0-100 %).")
        return

    monitoreo: bool = True
    ciclo: int = 0

    while monitoreo and ciclo < MAX_CICLOS_CONTROL:
        ciclo += 1
        if nivel in (0, 100):
            print(f"Ciclo {ciclo:02d} | ERROR: Falla de lectura del sensor.")
            monitoreo = False
        elif nivel < 15:
            print(f"Ciclo {ciclo:02d} | Nivel {nivel}%: Bomba encendida.")
            nivel += 5
        elif 15 <= nivel <= 85:
            print(f"Ciclo {ciclo:02d} | Nivel {nivel}%: Operación normal.")
            nivel += 2
        else:
            print(f"Ciclo {ciclo:02d} | Nivel {nivel}%: Bomba apagada.")
            nivel -= 40
            monitoreo = False


def ejecutar_destiladora_andres(caudal: float = 11.0) -> None:
    """T2-E4: Control de flujo en destiladora de bioetanol."""
    print("\n--- [Andrés González] T2-E4: Destiladora Bioetanol ---")
    for ciclo in range(1, MAX_CICLOS_CONTROL + 1):
        if caudal > 25.0:
            print(f"Ciclo {ciclo:02d} | Lote descartado por turbulencia.")
            break
        if caudal < 12.0:
            print(f"Ciclo {ciclo:02d} | {caudal:.1f} L/min: Abriendo válvula.")
            caudal += 1.5
        elif 12.0 <= caudal <= 18.0:
            print(f"Ciclo {ciclo:02d} | {caudal:.1f} L/min: Caudal óptimo.")
            caudal += 0.1
        else:
            print(f"Ciclo {ciclo:02d} | {caudal:.1f} L/min: Cerrando compuerta.")
            caudal -= 2.0


def ejecutar_baterias_jorge(voltios: float = 20.0) -> None:
    """T2-E5: Gestión de voltaje en banco de baterías 24 V (INA219)."""
    print("\n--- [Jorge Aldana] T2-E5: Banco de Baterías INA219 ---")
    chequeo_baterias: bool = True
    ciclo: int = 0

    while chequeo_baterias and ciclo < MAX_CICLOS_CONTROL:
        ciclo += 1
        if voltios > 30.0:
            print(f"Ciclo {ciclo:02d} | PELIGRO: {voltios:.1f} V. Fusible.")
            chequeo_baterias = False
        elif voltios < 21.0:
            print(f"Ciclo {ciclo:02d} | {voltios:.1f} V: Corte baja tensión.")
            voltios += 1.0
        elif 21.0 <= voltios <= 27.5:
            print(f"Ciclo {ciclo:02d} | {voltios:.1f} V: Flotación segura.")
            voltios += 0.2
        else:
            print(f"Ciclo {ciclo:02d} | {voltios:.1f} V: Disipador activo.")
            voltios -= 1.5


# =====================================================================
# MAPAS DE REGISTROS Y TELEMETRÍA NORMALIZADOS (TAREA 3)
# =====================================================================

MAPA_BME680_ANDRES: dict[str, dict[str, bool | int]] = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90},
}

REGISTRO_MPU6050_JORGE: dict[str, dict[str, str | int]] = {
    "0x3B": {"register_name": "ACCEL_XOUT_H", "bit_mask": 0xFF, "rate": 1000},
    "0x3D": {"register_name": "ACCEL_YOUT_H", "bit_mask": 0xFF, "rate": 1000},
    "0x6B": {"register_name": "PWR_MGMT_1", "bit_mask": 0x40, "rate": 100},
}

MODBUS_TUF2000M_CAMILA: dict[str, dict[str, str | float | int]] = {
    "0x0001": {"nombre": "Caudal instantaneo", "unit": "m3/h", "regs": 2},
    "0x0005": {"nombre": "Velocidad fluido", "unit": "m/s", "regs": 2},
    "0x0009": {"nombre": "Totalizador positivo", "unit": "m3", "regs": 2},
}

POWER_SDM630_ALVARO: dict[str, dict[str, str | float]] = {
    "0x00": {"phase": "L1", "data_format": "Float32", "alarm": 250.0},
    "0x02": {"phase": "L2", "data_format": "Float32", "alarm": 250.0},
    "0x06": {"phase": "L1", "data_format": "Float32", "alarm": 100.0},
    "0x46": {"phase": "System", "data_format": "Float32", "alarm": 52.0},
}


def consultar_sensores_grupo() -> None:
    """Consulta segura mediante .get() en los 4 diccionarios del grupo."""
    sensores: dict[str, dict[str, dict[str, object]]] = {
        "1": MAPA_BME680_ANDRES,
        "2": REGISTRO_MPU6050_JORGE,
        "3": MODBUS_TUF2000M_CAMILA,
        "4": POWER_SDM630_ALVARO,
    }
    print("\n--- Consulta Unificada de Registros (Tarea 3) ---")
    print("1: BME680 (Andrés) | 2: MPU6050 (Jorge)")
    print("3: TUF-2000M (Camila) | 4: SDM630 (Álvaro)")

    opcion: str = input("Seleccione sensor (1-4): ").strip()
    mapa_activo = sensores.get(opcion)
    if mapa_activo is None:
        print("Sensor no válido.")
        return

    print("Direcciones disponibles:", list(mapa_activo.keys()))
    for intento in range(1, MAX_CONSULTAS + 1):
        direccion: str = input(
            f"[{intento}/{MAX_CONSULTAS}] Dirección hex (o 'SALIR'): "
        ).strip()
        if direccion.upper() == "SALIR":
            break
        if not direccion or len(direccion) > MAX_LONGITUD_ENTRADA:
            print("Entrada inválida.")
            continue
        datos = mapa_activo.get(direccion)
        if datos is not None:
            print(f"Registro {direccion}: {datos}")
        else:
            print(f"La dirección '{direccion}' no existe en este mapa.")


def main() -> None:
    """Punto de entrada principal del sistema integrado Grupo 75."""
    print("=" * 64)
    print("SISTEMA INTEGRADO DE AUTOMATIZACIÓN Y TELEMETRÍA - GRUPO 75")
    print("=" * 64)
    ejecutar_autoclave_camila()
    ejecutar_bombeo_alvaro()
    ejecutar_destiladora_andres()
    ejecutar_baterias_jorge()
    consultar_sensores_grupo()
    print("\nEjecución finalizada correctamente.")


if __name__ == "__main__":
    main()