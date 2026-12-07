# Simulador de Sistemas de Potencia — Hito 1

Proyecto del curso **EL4203 – Programación Avanzada**.

## Alcance del Hito 1

Esta entrega implementa la arquitectura orientada a objetos del simulador:

- `ElementoRed`: clase padre.
- `Generador`: clase hija con potencia máxima, potencia actual y costo operativo.
- `Carga`: clase hija que representa la demanda eléctrica.
- `LineaTransmision`: clase hija que representa una conexión de la red.
- `SistemaPotencia`: clase gestora que administra los elementos de la red.

Se aplican **herencia**, **encapsulamiento**, atributos privados, getters/setters y docstrings.

## Estructura

```text
.
├── elemento_red.py
├── generador.py
├── carga.py
├── linea_transmision.py
├── sistema_potencia.py
├── main.py
└── .gitignore
```

## Ejecución

Desde la carpeta del proyecto:

```bash
python main.py
```

`main.py` crea un generador, una carga y una línea de transmisión, los incorpora a `SistemaPotencia` y realiza una prueba simple de encapsulamiento.

## Hito 3 - NumPy y flujo de red

En este hito se incorporaron nuevas funcionalidades para el análisis
matricial del sistema eléctrico:

- Construcción vectorizada de la matriz de admitancia nodal Ybus mediante NumPy.
- Resolución del sistema YV = I utilizando numpy.linalg.solve.
- Cálculo del perfil de voltajes de las barras.
- Generación y exportación de gráficos mediante Matplotlib.
- Validaciones para detectar errores durante la resolución del sistema.

### Aporte adicional del grupo

Como valor agregado al proyecto se implementó un diagnóstico automático
del perfil de voltajes, utilizando un rango de operación configurable.

También se incorporó un análisis simplificado de contingencias, que permite
retirar temporalmente una línea de transmisión, recalcular la matriz Ybus
y comparar el perfil de voltajes obtenido con el caso normal.

El simulador permite identificar automáticamente barras fuera del rango
establecido y visualizar gráficamente la comparación entre ambos escenarios.