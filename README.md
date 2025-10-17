# Juego: Piedra, Papel o Tijera

## Integrante
- Luis Miguel Garcia Correa

## Objetivo del Programa
Desarrollar un juego interactivo de "Piedra, Papel o Tijera" en Python que permita al usuario jugar contra la computadora, integrando conceptos clave de programación funcional, control de flujo, validación de entradas y generación aleatoria. Además, el juego muestra estadísticas detalladas de partidas ganadas, perdidas y empatadas durante la sesión, y ofrece la posibilidad de jugar múltiples rondas.

## Introducción
Este proyecto forma parte de la asignatura de Lógica de Programación y tiene como propósito aplicar los conocimientos adquiridos en las cuatro unidades del curso, incluyendo estructuras de datos, funciones, manejo de errores y entradas/salidas. El juego se ejecuta en consola y está diseñado para ser sencillo pero funcional, con una estructura modular que facilita su mantenimiento y escalabilidad.

## Tecnologías y Versiones
- **Lenguaje de programación:** Python 3.13  
- **Editor de código:** Visual Studio Code 1.81.0 (Octubre 2025)  
- **Sistema operativo:** macOS Sequoia  

## Descripción del proyecto
El programa permite al usuario ingresar su jugada (piedra, papel o tijera) y compite contra una jugada aleatoria generada por la computadora. Se valida la entrada del usuario para garantizar que sólo se acepten jugadas válidas o el comando para salir. Tras cada partida, se informa el resultado y se actualizan las estadísticas que incluyen el conteo de partidas jugadas, ganadas, perdidas y empatadas. El juego permite múltiples rondas hasta que el usuario decida salir.

## Funcionalidades principales
- Validación de entradas del usuario para evitar jugadas inválidas.  
- Generación aleatoria de la jugada de la computadora.  
- Determinación del ganador basado en reglas clásicas de piedra, papel o tijera.  
- Mantenimiento y presentación de estadísticas actualizadas tras cada partida.  
- Opción para continuar jugando o salir en cualquier momento.  
- Código modular separado en archivos (`main.py` y `game.py`) para mejor organización.  

## Diagrama de flujo

Se creó un diagrama de flujo para ilustrar la lógica del juego utilizando Mermaid. Este diagrama ayuda a visualizar el proceso del juego, desde la entrada del usuario, validación, jugada de la computadora, determinación del ganador, hasta la actualización de las estadísticas y la opción de continuar o salir.

El diagrama fue generado en Mermaid para facilitar su integración en documentación y para crear una referencia visual clara del funcionamiento del programa.

## Estructura del repositorio

- `main.py`: Archivo principal que contiene el ciclo de juego y la interacción con el usuario.  
- `game.py`: Módulo con funciones auxiliares para validar movimientos, generar jugadas aleatorias y determinar al ganador.  
- `README.md`: Documentación del proyecto con instrucciones y descripción.  

## Cómo ejecutar el proyecto

1. Clonar o descargar el repositorio.  
2. Abrir una terminal y navegar a la carpeta `piedra_papel_tijera`.  
3. Ejecutar el siguiente comando para iniciar el juego:

```bash
python3 main.py
