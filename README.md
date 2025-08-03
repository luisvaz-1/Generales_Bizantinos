
#  Problema de los Generales Bizantinos — Simulación en Python

##  Descripción

Este proyecto es una simulación del clásico problema de los **Generales Bizantinos**, una situación hipotética en la que un grupo de generales debe acordar una orden (atacar o retirarse) a pesar de que uno de ellos puede ser un traidor.

En esta simulación:

- Hay **un comandante** que lanza una orden (`atacar` o `retirarse`).
- Hay **tres generales**, cada uno ejecutándose en una terminal diferente.
- Uno de los generales es **traidor** y manipulará la información que recibe.
- Cada general escucha las órdenes del comandante y la información de los otros generales para tomar una decisión final.

##  Tecnologías y dependencias

- Python 3.8 o superior
- Uso de `threading` y `socket` para la comunicación.
- No requiere librerías externas.

## Estructura de ejecución

- **Terminal 1:** Ejecuta el **General 1**  
- **Terminal 2:** Ejecuta el **General 2**  
- **Terminal 3:** Ejecuta el **General 3 (el traidor)**  
- **Terminal 4:** Ejecuta el **Comandante**

Cada terminal ejecuta una instancia de Python que se comunica por **sockets TCP/IP**. El comandante envía una orden, y los generales intercambian entre sí los mensajes para decidir si todos tienen el mismo mensaje o detectan inconsistencias.

##  Ejecución

1. **Clona este repositorio:**

```bash
git clone https://github.com/luisvaz-1/generales-bizantinos.git
cd generales-bizantinos
```

2. **Ejecuta las terminales en este orden:**

- Terminal 1:
```bash
python general.py --id 1
```

- Terminal 2:
```bash
python general.py --id 2
```

- Terminal 3:
```bash
python general.py --id 3 --traitor
```

- Terminal 4:
```bash
python comandante.py
```

3. **El Comandante ingresará una orden:**

```
Ingresa la orden (atacar/retirarse): atacar
```

4. **Cada general imprimirá su decisión final después del consenso.**

##  Lógica del traidor

Uno de los generales ha sido marcado como traidor. Este general puede:
- Enviar una orden distinta a la que recibió.
- Manipular la decisión de los demás.

El objetivo de la simulación es ver si los generales leales pueden llegar a un consenso válido **a pesar de un traidor**.

##  Ejemplo de salida (General leal)

```
General 2 recibió orden: atacar
Mensajes recibidos de otros generales: atacar, atacar, retirarse
Decisión final: No hay consenso. ¡Alerta de traición!
```

##  Consideraciones

- Esta implementación simplifica el algoritmo original de Lamport.
- En sistemas reales, se requeriría tolerancia a fallos más robusta como PBFT o Raft.
