# =====================================================
# Problema 4: Videoteca Digital
# Fase 5 — Fundamentos de Programación
# =====================================================

# ---------------- MATRIZ DE DATOS ----------------
catalogo = [
    ["Avatar: El camino del agua", 2022, 9, "Aventura"],
    ["Spiderman: Sin camino a casa", 2021, 9, "Acción"],
    ["Barbie", 2023, 8, "Comedia"],
    ["Oppenheimer", 2023, 10, "Drama"],
    ["Avengers: Endgame", 2019, 8, "Acción"],
    ["El rey león (remake)", 2019, 7, "Aventura"],
    ["Frozen II", 2019, 7, "Animación"]
]

# ---------------- FUNCIÓN ----------------
def contar_titulos(catalogo, umbral_calificacion, anio_limite):
    contador = 0
    for registro in catalogo:
        calificacion = registro[2]
        anio = registro[1]
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador = contador + 1
    return contador

# ---------------- PROGRAMA PRINCIPAL ----------------
if __name__ == "__main__":
    calificacion_minima = 8
    anio_minimo = 2020
    resultado = contar_titulos(catalogo, calificacion_minima, anio_minimo)
    print(f"Cantidad de títulos que cumplen los criterios: {resultado}")

