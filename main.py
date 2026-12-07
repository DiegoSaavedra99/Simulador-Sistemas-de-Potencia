import numpy as np

from linea_transmision import LineaTransmision
from nodo import Nodo
from sistema_potencia import SistemaPotencia

# Aqui probamos que funciona bien la contruccion del Y_bus agragandole el valor de la reactancia.

print("Simulador de Sistema de Potencia")
print()

# Primero creamos la red

print("Creación red eléctrica")

sistema_red = SistemaPotencia()

nodo_1 = Nodo("Barra_Quillota", "Barra Quillota")

nodo_2 = Nodo("Barra_Charrua", "Barra Charrúa")

nodo_3 = Nodo("Barra_AltoJahuel", "Barra Alto Jahuel")

sistema_red.agregar_nodo(nodo_1)
sistema_red.agregar_nodo(nodo_2)
sistema_red.agregar_nodo(nodo_3)

linea_1 = LineaTransmision(
    "L1",
    "Línea Quillota-Charrúa",
    "Barra_Quillota",
    "Barra_Charrua",
    0.10
)

linea_2 = LineaTransmision(
    "L2",
    "Línea Charrúa-Alto Jahuel",
    "Barra_Charrua",
    "Barra_AltoJahuel",
    0.20
)

linea_3 = LineaTransmision(
    "L3",
    "Línea Quillota-Alto Jahuel",
    "Barra_Quillota",
    "Barra_AltoJahuel",
    0.25
)

sistema_red.agregar_elemento(linea_1)
sistema_red.agregar_elemento(linea_2)
sistema_red.agregar_elemento(linea_3)

print("Nodos: Quillota, Charrúa y Alto Jahuel")
print("Líneas: L1, L2 y L3")


# Construimos la matriz Y_bus

print()
print("Construcción de la Matriz Y_bus")

ids_nodos, ybus = sistema_red.construir_ybus()

print("\nOrden de las barras:")
print(ids_nodos)

print("\nMatriz Ybus:")
print(ybus)


# Resolvemos el flujo y se evalua el sistema.
# Prueba de que se resuelve la matriz de admitancia para encontrar los voltajes de las barras.

print()
print("Resolución del sistema")

inyecciones = np.array(
    [0 + 0j,
    0 - 0.3j,
    0 + 0.3j],
    dtype=complex)

ids_nodos, voltajes = sistema_red.resolver_voltajes(inyecciones)

diagnostico = sistema_red.diagnosticar_voltajes(ids_nodos, voltajes)

print("\nMagnitudes de voltaje [p.u.]:")
print(np.round(np.abs(voltajes), 4))

print("\nDiagnóstico automático:")
print()
print("Voltaje mínimo:",
    round(diagnostico["voltaje_minimo"], 4),
    "p.u. -", diagnostico["barra_minima"])

print("Voltaje máximo:",
    round(diagnostico["voltaje_maximo"], 4),
    "p.u. -", diagnostico["barra_maxima"])

print("Barras fuera de rango:", diagnostico["cantidad_fuera"])

print("Estado general:", diagnostico["estado_general"])


# Se análizan los resultados tras la contingencia (que falte una linea).
# Prueba que analiza al sacar una linea.

print()
print("Análisis de la contingencia")

comparacion = sistema_red.comparar_contingencia(inyecciones, "L1")

print("\nLínea retirada:")
print(comparacion["linea_fuera"])

print("\nVoltajes (caso normal) [p.u.]:")
print(np.round(comparacion["voltajes_normales"], 4))

print("\nVoltajes (contingencia) [p.u.]:")
print(np.round(comparacion["voltajes_contingencia"], 4))

print("\nVariación de voltaje [p.u.]:")
print(np.round(comparacion["variacion"], 4))

print("\nEstado del caso normal:",comparacion["diagnostico_normal"]["estado_general"])

print("Estado con contingencia:",comparacion["diagnostico_contingencia"]["estado_general"])

print("Barras fuera de rango:",comparacion["diagnostico_contingencia"]["barras_fuera"])


# En base a los resultados creamos los gráficos.

print()
print("Creación de los gráficos:")

sistema_red.graficar_perfil_voltajes(ids_nodos, voltajes)

sistema_red.graficar_comparacion_contingencia(comparacion)