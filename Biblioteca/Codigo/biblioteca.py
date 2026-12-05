# Fase 5 - Problema 1: Biblioteca - Préstamos de libros
# Estudiante: Lina Marcela Córdoba Córdoba
# Programa: Administración de Empresas - UNAD

# Matriz de Libros: [Codigo, Titulo, Ejemplares Totales]
libros = [
    ["L001", "Cien anios de soledad", 5],
    ["L002", "Don Quijote", 3],
    ["L003", "El Principito", 4],
    ["L004", "Matematicas Basicas", 6],
    ["L005", "Programacion Python", 2],
    ["L006", "Historia de Colombia", 3],
    ["L007", "Ingles Facil", 4],
    ["L008", "Administracion", 5]
]

# Matriz de Préstamos: [Usuario, Codigo Libro, Dias de prestamo]
# 5 usuarios hicieron préstamos
prestamos = [
    ["Usuario 1", "L001", 7],
    ["Usuario 2", "L001", 5],
    ["Usuario 3", "L003", 7],
    ["Usuario 4", "L005", 3],
    ["Usuario 5", "L005", 7],
    ["Usuario 1", "L004", 7],
    ["Usuario 2", "L008", 4]
]

# Función: contar cuántos préstamos tiene un libro
def contar_prestamos(codigo_libro):
    contador = 0
    for p in prestamos:
        if p[1] == codigo_libro:
            contador = contador + 1
    return contador

# Programa principal
print("--- REPORTE BIBLIOTECA ---")
for libro in libros:
    codigo = libro[0]
    titulo = libro[1]
    total = libro[2]
    prestados = contar_prestamos(codigo)
    disponibles = total - prestados
    print(f"Libro: {titulo} - Prestamos: {prestados} - Disponibles: {disponibles}")
