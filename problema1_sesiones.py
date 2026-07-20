# ============================================================
# Nombre del estudiante: Jeferson Barbosa Artunduaga
# Grupo: 213022A_2202
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación - Código 213022
# Fase 5 - Evaluación Final POA
# Problema 1: Análisis de nivel de compromiso de sesiones
# Código Fuente: Autoría propia
# ============================================================

# ── Datos iniciales: matriz con al menos 5 filas ──────────
# Formato: [ID Cliente, Duración (segundos), Eventos Clics]
SESIONES = [
    [1001, 210, 12],   # Duración > 180 y Clics > 8  → Alto
    [1002, 45,  2],    # Duración < 60  y Clics < 3  → Bajo
    [1003, 120, 5],    # Ninguna condición extrema   → Medio
    [1004, 300, 15],   # Duración > 180 y Clics > 8  → Alto
    [1005, 55,  10],   # Duración < 60               → Bajo
    [1006, 90,  1],    # Clics < 3                   → Bajo
    [1007, 200, 7],    # Duración > 180, Clics <= 8  → Medio
]

# Índices de columnas de la matriz
IDX_ID       = 0
IDX_DURACION = 1
IDX_CLICS    = 2


def clasificar_compromiso(duracion, clics):
    """
    Clasifica el nivel de compromiso de una sesión.

    Parámetros:
        duracion (int): Duración de la sesión en segundos.
        clics    (int): Número de eventos clic registrados.

    Retorna:
        str: "Alto"  si Duración > 180 Y Clics > 8.
             "Bajo"  si Duración < 60  O Clics < 3.
             "Medio" en todos los demás casos.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones):
    """
    Recorre la matriz de sesiones, clasifica cada una y
    genera el informe final con ID y nivel de compromiso.

    Parámetros:
        sesiones (list): Matriz con filas [ID, Duración, Clics].
    """
    print("=" * 50)
    print("   INFORME DE NIVEL DE COMPROMISO DE SESIONES")
    print("=" * 50)
    print(f"  {'ID Cliente':^12} {'Duración (s)':^14} {'Clics':^8} {'Compromiso':^12}")
    print(f"  {'─'*12} {'─'*14} {'─'*8} {'─'*12}")

    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}

    for sesion in sesiones:
        id_cliente = sesion[IDX_ID]
        duracion   = sesion[IDX_DURACION]
        clics      = sesion[IDX_CLICS]

        nivel = clasificar_compromiso(duracion, clics)
        conteo[nivel] += 1

        print(f"  {id_cliente:^12} {duracion:^14} {clics:^8} {nivel:^12}")

    print("=" * 50)
    print("  RESUMEN:")
    print(f"    Sesiones Alto  : {conteo['Alto']}")
    print(f"    Sesiones Medio : {conteo['Medio']}")
    print(f"    Sesiones Bajo  : {conteo['Bajo']}")
    print(f"    Total sesiones : {len(sesiones)}")
    print("=" * 50)


# ── Programa principal ────────────────────────────────────
generar_informe(SESIONES)
input("\nPresione ENTER para cerrar...")
