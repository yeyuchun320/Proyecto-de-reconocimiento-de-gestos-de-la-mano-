\# Reconocimiento de gestos de la mano mediante aprendizaje profundo



\*\*Análisis comparativo y optimización de arquitecturas de aprendizaje profundo para el reconocimiento de gestos de la mano mediante vídeo.\*\*



Proyecto individual de la asignatura \*\*Aprendizaje Profundo\*\*, del Grado en Ciberseguridad e Inteligencia Artificial de la Universidad de Málaga (curso 2026–2027).



\---



\## 1. Descripción del proyecto



Este proyecto desarrolla un sistema de clasificación de tres gestos de la mano mediante vídeo:



\- ✊ \*\*Piedra\*\*

\- ✋ \*\*Papel\*\*

\- ✌️ \*\*Tijera\*\*



El objetivo principal es comparar cuatro arquitecturas de aprendizaje profundo y estudiar si el procesamiento temporal de los fotogramas aporta ventajas frente a una clasificación basada principalmente en características visuales.



Se han implementado y evaluado las siguientes arquitecturas:



1\. CNN (Convolutional Neural Network).

2\. CNN-RNN (Convolutional Neural Network + Recurrent Neural Network).

3\. CNN-LSTM (Convolutional Neural Network + Long Short-Term Memory).

4\. CNN-Transformer (Convolutional Neural Network + Transformer Encoder).



También se compara el uso del fotograma completo con una región de interés (ROI) alrededor de la mano.



\## 2. Arquitectura general



El sistema utiliza dos componentes principales:



\- \*\*MediaPipe Hands:\*\* detección de la mano y localización de sus 21 puntos de referencia.

\- \*\*PyTorch:\*\* ejecución del modelo de clasificación previamente entrenado y exportado a TorchScript.



El flujo de funcionamiento es:



1\. Captura de vídeo mediante la cámara.

2\. Detección de la mano mediante MediaPipe.

3\. Preparación de los fotogramas.

4\. Extracción y visualización de los puntos de referencia.

5\. Procesamiento mediante el modelo de aprendizaje profundo.

6\. Visualización de la predicción: piedra, papel o tijera.



La aplicación muestra información visual de la detección de la mano y la predicción del clasificador.



\## 3. Conjunto de datos



Se creó un conjunto de datos propio compuesto por:



| Característica | Descripción |

|---|---|

| Número de vídeos | 108 |

| Clases | Piedra, papel y tijera |

| Vídeos por clase | 36 |

| Participantes | 1 |

| Mano utilizada | Izquierda |

| Duración | 2 segundos |

| Fotogramas por secuencia | 20 |

| Resolución de entrada | 112 × 112 píxeles |



Los vídeos se organizaron en seis sesiones:



| Partición | Sesiones | Vídeos |

|---|---|---:|

| Entrenamiento | s01, s02 y s04 | 72 |

| Validación | s03 | 18 |

| Test principal | s05 | 18 |

| Comprobación adicional | s06 | 18 |



El conjunto de datos original no se incluye en este repositorio público por motivos de privacidad.



\## 4. Resultados experimentales



La evaluación principal se realizó sobre la sesión s05 utilizando cinco semillas de entrenamiento.



\### Comparación de arquitecturas



Accuracy media (%):



| Arquitectura | Fotograma completo | ROI |

|---|---:|---:|

| CNN | 91,11 % | 96,67 % |

| CNN-RNN | 93,33 % | 98,89 % |

| CNN-LSTM | 95,56 % | 98,89 % |

| CNN-Transformer | 94,44 % | 98,89 % |



Los resultados muestran que la entrada ROI obtiene mejores valores en esta sesión. Sin embargo, no permiten afirmar que una arquitectura sea universalmente superior a las demás.



\### Análisis temporal



Las pruebas de inversión y barajado de fotogramas produjeron cambios reducidos en las predicciones.



Esto indica que los modelos utilizan principalmente la información visual de las posturas de la mano. No existe evidencia suficiente para afirmar que hayan aprendido completamente la dinámica temporal de los gestos.



Los resultados completos y los análisis adicionales están disponibles en `resultados/estatico/publicos/`.



\## 5. Estructura del repositorio



```text

proyecto\_gestos/

│

├── app/

│   ├── app\_local\_con\_visualizacion.py

│   ├── modelo.pt

│   └── meta.json

│

├── docs/

│   ├── Informe\_lab6\_gesto\_mano.pdf

│   ├── informe\_gestos.tex

│   └── propuesta\_proyecto\_individual.pdf

│

├── resultados/

│   └── estatico/

│       └── publicos/

│           ├── aciertos\_por\_video.csv

│           ├── busqueda\_validacion.csv

│           ├── efecto\_roi.csv

│           ├── estabilidad\_semillas.csv

│           ├── loso\_sesiones.csv

│           ├── regularizacion.csv

│           ├── sensibilidad\_temporal.csv

│           ├── test\_por\_semilla.csv

│           └── test\_resumen.csv

│

├── requirements.txt

└── .gitignore

```



\### Archivos principales



\- `app\_local\_con\_visualizacion.py`: aplicación local que utiliza la cámara y muestra las detecciones y predicciones.

\- `modelo.pt`: modelo entrenado exportado a TorchScript.

\- `meta.json`: metadatos y configuración del modelo.

\- `requirements.txt`: dependencias necesarias para ejecutar el proyecto.

\- `docs/`: informe académico y documentación.

\- `resultados/estatico/publicos/`: resultados experimentales anonimizados.



\## 6. Instalación y ejecución



\### Requisitos previos



\- Windows 10 u 11.

\- Python 3.12.

\- Visual Studio Code (recomendado).

\- Una cámara web.

\- Git para clonar el repositorio.



\### Paso 1. Clonar el repositorio



Abre PowerShell y ejecuta:



```powershell

git clone "https://github.com/yeyuchun320/Proyecto-de-reconocimiento-de-gestos-de-la-mano-.git"

```



Entra en la carpeta:



```powershell

cd Proyecto-de-reconocimiento-de-gestos-de-la-mano-

```



\### Paso 2. Crear el entorno virtual



Desde la raíz del proyecto:



```powershell

py -3.12 -m venv .\\app\\.venv

```



Este comando crea un entorno virtual independiente dentro de `app`.



\### Paso 3. Crear una unidad virtual para evitar problemas de rutas largas



En Windows, algunas operaciones internas de MediaPipe pueden presentar problemas cuando las rutas son demasiado largas.



Para evitarlo, se recomienda utilizar una unidad virtual de Windows que apunte directamente a la carpeta `app`.



Ejecuta:



```powershell

$raiz = (Get-Location).Path

$carpeta = Join-Path $raiz 'app'



subst R: $carpeta

Set-Location R:\\

```



Ahora la carpeta de la aplicación estará accesible mediante `R:\\`.



\### Paso 4. Activar el entorno virtual



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



Si aparece `(.venv)` al principio de la terminal, el entorno está activado.



\### Paso 5. Instalar las dependencias



Ejecuta:



```powershell

python -m pip install --upgrade pip

python -m pip install -r "$raiz\\requirements.txt"

```



Las dependencias principales son:



\- NumPy

\- OpenCV

\- MediaPipe

\- PyTorch



\### Paso 6. Abrir la aplicación



Comprueba que estás en `R:\\`:



```powershell

Get-Location

```



Ejecuta:



```powershell

python .\\app\_local\_con\_visualizacion.py

```



También puedes abrir la carpeta `app` en Visual Studio Code y ejecutar `app\_local\_con\_visualizacion.py` con el intérprete:



```text

app\\.venv\\Scripts\\python.exe

```



\### Paso 7. Utilizar la aplicación



1\. Permite el acceso a la cámara cuando Windows lo solicite.

2\. Coloca la mano delante de la cámara.

3\. Realiza uno de los tres gestos: piedra, papel o tijera.

4\. Observa los puntos de referencia y la caja de detección de MediaPipe.

5\. Comprueba la predicción que muestra el clasificador.



Para cerrar la aplicación, utiliza la tecla de salida configurada en el código.



\*\*Nota:\*\* la aplicación utiliza el modelo previamente entrenado. No es necesario ejecutar el entrenamiento para realizar las predicciones.



\## 7. Limitaciones



Este proyecto presenta algunas limitaciones que deben tenerse en cuenta:



\- El conjunto de datos contiene vídeos de una sola persona.

\- Las grabaciones utilizan exclusivamente la mano izquierda.

\- El número de vídeos es reducido.

\- Las condiciones de grabación son relativamente similares.

\- La detección de una mano mediante MediaPipe no garantiza una clasificación correcta.

\- Algunos recortes ROI presentan imperfecciones.

\- Los resultados elevados de una sesión no demuestran generalización a personas diferentes.

\- Las pruebas temporales no demuestran un aprendizaje completo del movimiento dinámico.



Por tanto, el sistema debe considerarse un prototipo experimental de clasificación de posturas de la mano mediante vídeo.



\## 8. Trabajo futuro



Como posibles mejoras se plantean:



\- Incorporar más participantes y ambas manos.

\- Ampliar el conjunto de datos.

\- Utilizar fondos e iluminaciones diferentes.

\- Mejorar la detección y calidad de los recortes ROI.

\- Evaluar con personas que no hayan participado en el entrenamiento.

\- Diseñar experimentos que requieran analizar realmente el movimiento temporal.

\- Incorporar una opción para rechazar gestos desconocidos.



\## 9. Documentación



El informe académico completo, con la metodología, experimentos, resultados, análisis y conclusiones, está disponible en:



\- `docs/Informe\_lab6\_gesto\_mano.pdf`

\- `docs/informe\_gestos.tex`



También se incluye la propuesta inicial del proyecto.



\## 10. Autor



\*\*Yuchun Ye Wang\*\*



Grado en Ciberseguridad e Inteligencia Artificial  

Universidad de Málaga  

Curso académico 2026–2027



\---



\*Proyecto académico de aprendizaje profundo y visión artificial.\*

