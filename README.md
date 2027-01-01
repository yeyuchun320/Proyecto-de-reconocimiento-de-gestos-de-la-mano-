# Reconocimiento de gestos de la mano mediante aprendizaje profundo

**Análisis comparativo y optimización de arquitecturas de aprendizaje profundo para el reconocimiento de gestos de la mano mediante vídeo.**

Proyecto individual de la asignatura **Aprendizaje Profundo**, del Grado en Ciberseguridad e Inteligencia Artificial de la Universidad de Málaga (curso 2026–2027).

---

## 1. Descripción del proyecto

Este proyecto desarrolla un sistema de clasificación de tres gestos de la mano mediante vídeo:

- ✊ **Piedra**
- ✋ **Papel**
- ✌️ **Tijera**

El objetivo principal es comparar cuatro arquitecturas de aprendizaje profundo y estudiar si el procesamiento temporal de los fotogramas aporta ventajas frente a una clasificación basada principalmente en características visuales.

Se han implementado y evaluado las siguientes arquitecturas:

1. **CNN** (Convolutional Neural Network).
2. **CNN-RNN** (Convolutional Neural Network + Recurrent Neural Network).
3. **CNN-LSTM** (Convolutional Neural Network + Long Short-Term Memory).
4. **CNN-Transformer** (Convolutional Neural Network + Transformer Encoder).

También se compara el uso del fotograma completo con una región de interés (ROI) alrededor de la mano.

### Restricción de reconocimiento de la mano

**El modelo ha sido entrenado exclusivamente con vídeos e imágenes de la mano izquierda.** Por tanto, está diseñado para reconocer los gestos realizados con dicha mano.

Aunque MediaPipe Hands permite detectar tanto la mano izquierda como la derecha y localizar sus puntos de referencia, esto no significa que el clasificador pueda reconocer correctamente los gestos de ambas manos.

El funcionamiento del clasificador con la mano derecha no está garantizado, ya que no se han utilizado muestras de esta mano durante el entrenamiento ni se ha validado específicamente su rendimiento con ella.

## 2. Arquitectura general

El sistema utiliza dos componentes principales:

- **MediaPipe Hands:** detección de la mano y localización de sus 21 puntos de referencia (landmarks).
- **PyTorch:** ejecución del modelo de clasificación previamente entrenado y exportado a TorchScript.

El flujo de funcionamiento es:

1. Captura de vídeo mediante la cámara.
2. Detección de la mano mediante MediaPipe.
3. Preparación de los fotogramas.
4. Extracción y visualización de los puntos de referencia.
5. Procesamiento mediante el modelo de aprendizaje profundo.
6. Visualización de la predicción: piedra, papel o tijera.

La aplicación muestra información visual de la detección de la mano, los puntos de referencia y la predicción del clasificador.

**Importante:** MediaPipe se encarga de detectar la mano, mientras que el modelo de aprendizaje profundo se encarga de clasificar el gesto. Son dos tareas diferentes.

## 3. Conjunto de datos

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

## 4. Resultados experimentales

La evaluación principal se realizó sobre la sesión s05 utilizando cinco semillas de entrenamiento.

### 4.1. Comparación de arquitecturas

Accuracy media (%):

| Arquitectura | Fotograma completo | ROI |
|---|---:|---:|
| CNN | 91,11 % | 96,67 % |
| CNN-RNN | 93,33 % | 98,89 % |
| CNN-LSTM | 95,56 % | 98,89 % |
| CNN-Transformer | 94,44 % | 98,89 % |

Los resultados muestran que la entrada ROI obtiene mejores valores en esta sesión. Sin embargo, no permiten afirmar que una arquitectura sea universalmente superior a las demás.

### 4.2. Análisis temporal

Las pruebas de inversión y barajado de fotogramas produjeron cambios reducidos en las predicciones.

Esto indica que los modelos utilizan principalmente la información visual de las posturas de la mano. No existe evidencia suficiente para afirmar que hayan aprendido completamente la dinámica temporal de los gestos.

Los resultados completos y los análisis adicionales están disponibles en `resultados/estatico/publicos/`.

### 4.3. Reproducibilidad experimental

Los resultados publicados incluyen:

- Comparación entre modelos y entradas.
- Estabilidad de los resultados entre distintas semillas.
- Efecto del uso de ROI.
- Búsqueda de hiperparámetros.
- Evaluación de regularización.
- Sensibilidad al orden temporal de los fotogramas.
- Evaluación por sesiones.
- Resultados individuales de las semillas.

Los archivos CSV permiten consultar y analizar los resultados experimentales sin necesidad de acceder al conjunto de datos original.

## 5. Estructura del repositorio

```text
proyecto_gestos/
│
├── app/
│   ├── app_local_con_visualizacion.py
│   ├── modelo.pt
│   ├── meta.json
│   └── .gitignore
│
├── docs/
│   ├── Informe_lab6_gesto_mano.pdf
│   ├── informe_gestos.tex
│   └── propuesta_proyecto_individual.pdf
│
├── resultados/
│   └── estatico/
│       └── publicos/
│           ├── aciertos_por_video.csv
│           ├── busqueda_validacion.csv
│           ├── efecto_roi.csv
│           ├── estabilidad_semillas.csv
│           ├── loso_sesiones.csv
│           ├── regularizacion.csv
│           ├── sensibilidad_temporal.csv
│           ├── test_por_semilla.csv
│           └── test_resumen.csv
│
├── requirements.txt
└── .gitignore
```

### Archivos principales

| Archivo | Función |
|---|---|
| `app_local_con_visualizacion.py` | Aplicación local de reconocimiento mediante cámara. |
| `modelo.pt` | Modelo entrenado exportado a TorchScript. |
| `meta.json` | Metadatos y configuración del modelo. |
| `requirements.txt` | Dependencias necesarias para ejecutar el proyecto. |
| `docs/` | Informe académico y documentación. |
| `resultados/estatico/publicos/` | Resultados experimentales anonimizados. |

El entorno virtual `.venv`, los vídeos originales, el conjunto de datos privado y los checkpoints experimentales no se incluyen en el repositorio.

## 6. Instalación y ejecución

Esta sección explica cómo instalar las dependencias y ejecutar la aplicación de reconocimiento de gestos en Windows.

### 6.1. Requisitos previos

Antes de comenzar, se necesitan los siguientes elementos:

- Windows 10 u 11.
- Python 3.12 de 64 bits.
- Visual Studio Code (recomendado).
- Una cámara web.
- Git para clonar el repositorio.
- Conexión a Internet para instalar las dependencias.

### Paso 1. Clonar el repositorio

Abre PowerShell y ejecuta:

```powershell
git clone "https://github.com/yeyuchun320/Proyecto-de-reconocimiento-de-gestos-de-la-mano-.git"
```

Entra en la carpeta del proyecto:

```powershell
cd Proyecto-de-reconocimiento-de-gestos-de-la-mano-
```

A partir de este momento, los comandos se ejecutarán desde la raíz del proyecto.

### Paso 2. Crear el entorno virtual

Desde la raíz del proyecto, ejecuta:

```powershell
py -3.12 -m venv .\app\.venv
```

Este comando crea un entorno virtual independiente dentro de la carpeta `app`.

La estructura resultante será:

```text
app/
├── .venv/
├── app_local_con_visualizacion.py
├── modelo.pt
└── meta.json
```

### Paso 3. Crear una unidad virtual para evitar problemas de rutas largas

En Windows, algunas operaciones internas de MediaPipe pueden presentar problemas cuando las rutas de los archivos son demasiado largas.

Para evitar este problema, se recomienda utilizar una unidad virtual de Windows que apunte directamente a la carpeta `app`.

Desde la raíz del proyecto, ejecuta:

```powershell
$raiz = (Get-Location).Path
$carpeta = Join-Path $raiz 'app'

subst R: $carpeta
Set-Location R:\
```

La carpeta de la aplicación estará ahora accesible mediante la unidad `R:`.

Por ejemplo:

```text
Ruta original:
C:\Users\Usuario\...\proyecto_gestos\app\

Ruta mediante unidad virtual:
R:\
```

Esta configuración reduce la longitud de las rutas que utiliza MediaPipe.

**Nota:** si la unidad `R:` ya está ocupada, utiliza otra letra disponible y adapta los comandos siguientes.

### Paso 4. Activar el entorno virtual

Una vez dentro de `R:\`, ejecuta:

```powershell
.\.venv\Scripts\Activate.ps1
```

Si la activación se realiza correctamente, aparecerá `(.venv)` al principio de la terminal.

Por ejemplo:

```text
(.venv) PS R:\>
```

Esto indica que Python está utilizando el entorno virtual del proyecto.

### Paso 5. Instalar las dependencias

Con el entorno virtual activado, instala las dependencias desde el archivo `requirements.txt` situado en la raíz del proyecto:

```powershell
python -m pip install --upgrade pip
python -m pip install -r "$raiz\requirements.txt"
```

Las dependencias principales son:

| Biblioteca | Función |
|---|---|
| NumPy | Operaciones numéricas y manipulación de datos. |
| OpenCV | Captura y procesamiento de vídeo mediante la cámara. |
| MediaPipe | Detección de la mano y sus landmarks. |
| PyTorch | Carga y ejecución del modelo entrenado. |

Comprueba que las dependencias están correctamente instaladas:

```powershell
python -m pip check
```

El resultado esperado es:

```text
No broken requirements found.
```

### Paso 6. Abrir y ejecutar la aplicación

Comprueba que estás dentro de la unidad virtual:

```powershell
Get-Location
```

El resultado debe mostrar:

```text
R:\
```

Ejecuta la aplicación:

```powershell
python .\app_local_con_visualizacion.py
```

También puedes utilizar Visual Studio Code:

1. Abre la carpeta `app` desde la unidad `R:`.
2. Abre `app_local_con_visualizacion.py`.
3. Pulsa `Ctrl + Shift + P`.
4. Selecciona `Python: Select Interpreter`.
5. Selecciona el intérprete:

```text
R:\.venv\Scripts\python.exe
```

6. Ejecuta el archivo mediante **Run Python File**.

### Paso 7. Utilizar la aplicación

Una vez iniciada la aplicación:

1. Permite el acceso a la cámara cuando Windows lo solicite.
2. Coloca la mano izquierda delante de la cámara.
3. Realiza uno de los tres gestos: piedra, papel o tijera.
4. Observa los puntos de referencia y la caja de detección de MediaPipe.
5. Comprueba la predicción que muestra el clasificador.

**Importante: utiliza exclusivamente la mano izquierda.**

Aunque MediaPipe puede detectar la mano derecha, el clasificador ha sido entrenado exclusivamente con la mano izquierda. Por tanto, las predicciones con la mano derecha pueden ser incorrectas y no están garantizadas.

Para cerrar la aplicación, utiliza la tecla de salida configurada en el código.

**Nota:** la aplicación utiliza el modelo previamente entrenado `modelo.pt`. No es necesario ejecutar el entrenamiento ni descargar el conjunto de datos original para realizar las predicciones.

### Paso 8. Volver a ejecutar la aplicación en el futuro

Después de completar la instalación inicial, no es necesario crear de nuevo el entorno virtual ni reinstalar las dependencias.

Si se cierra la terminal o se reinicia Windows, vuelve a crear la unidad virtual:

```powershell
$carpeta = 'RUTA_COMPLETA_A_LA_CARPETA_APP'

subst R: $carpeta
Set-Location R:\
```

Sustituye `RUTA_COMPLETA_A_LA_CARPETA_APP` por la ruta de la carpeta `app` de tu proyecto.

Activa el entorno:

```powershell
.\.venv\Scripts\Activate.ps1
```

Y ejecuta:

```powershell
python .\app_local_con_visualizacion.py
```

## 7. Limitaciones

Este proyecto presenta algunas limitaciones que deben tenerse en cuenta:

- **Reconocimiento limitado a la mano izquierda:** el conjunto de entrenamiento contiene exclusivamente muestras de la mano izquierda. El modelo no ha sido entrenado ni validado específicamente con la mano derecha, por lo que no se garantiza su funcionamiento con ella.
- **Número reducido de participantes:** los vídeos proceden de una sola persona.
- **Tamaño del conjunto de datos:** el número de vídeos es limitado.
- **Condiciones de grabación:** las condiciones de grabación son relativamente similares.
- **Detección y clasificación:** la detección correcta de una mano mediante MediaPipe no garantiza una clasificación correcta del gesto.
- **Recortes ROI:** algunos recortes presentan imperfecciones y pueden incluir elementos ajenos a la mano.
- **Generalización:** los resultados obtenidos en una sesión no demuestran que el modelo pueda generalizar correctamente a personas diferentes.
- **Aprendizaje temporal:** las pruebas temporales no demuestran un aprendizaje completo de la dinámica del movimiento.

Por tanto, el sistema debe considerarse un prototipo experimental de clasificación de posturas de la mano mediante vídeo, con una evaluación limitada a las condiciones descritas.

## 8. Trabajo futuro

Como posibles mejoras se plantean:

- Incorporar más participantes y ambas manos.
- Ampliar el conjunto de datos.
- Utilizar fondos e iluminaciones diferentes.
- Mejorar la detección y calidad de los recortes ROI.
- Evaluar con personas que no hayan participado en el entrenamiento.
- Diseñar experimentos que requieran analizar realmente el movimiento temporal.
- Incorporar una opción para rechazar gestos desconocidos.
- Entrenar y evaluar modelos específicos para la mano derecha.
- Estudiar la generalización del sistema en condiciones de uso más variadas.

## 9. Documentación

El informe académico completo, con la metodología, experimentos, resultados, análisis y conclusiones, está disponible en:

- [Informe académico en PDF](docs/Informe_lab6_gesto_mano.pdf)
- [Código fuente del informe LaTeX](docs/informe_gestos.tex)
- [Propuesta inicial del proyecto en PDF](docs/propuesta_proyecto_individual.pdf)

Los resultados experimentales anonimizados se encuentran en `resultados/estatico/publicos/`.

## 10. Autor

**Yuchun Ye Wang**

Grado en Ciberseguridad e Inteligencia Artificial  
Universidad de Málaga  
Curso académico 2026–2027

---

*Proyecto académico de aprendizaje profundo y visión artificial.*
