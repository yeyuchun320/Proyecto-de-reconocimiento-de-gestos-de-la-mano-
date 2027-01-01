import json
import time

import cv2
import mediapipe as mp
import numpy as np
import torch

# Archivos necesarios en la misma carpeta que este script:
#   app_local_con_visualizacion.py, meta.json y modelo.pt
with open("meta.json", encoding="utf-8") as archivo:
    meta = json.load(archivo)

modelo = torch.jit.load("modelo.pt", map_location="cpu").eval()
L, T, DUR = meta["TAMANO"], meta["T"], meta["DURACION"]
CLASES = meta["CLASES"]

mp_manos = mp.solutions.hands
mp_dibujo = mp.solutions.drawing_utils
mp_estilos = mp.solutions.drawing_styles

# MediaPipe detecta una mano y estima sus 21 puntos de referencia.
manos = mp_manos.Hands(
    static_image_mode=False,
    max_num_hands=1,
    model_complexity=1,
    min_detection_confidence=0.55,
    min_tracking_confidence=0.55,
)


def letterbox(frame):
    """Mantiene la misma preparación de imagen que la aplicación original."""
    h, w = frame.shape[:2]
    escala = L / max(h, w)
    nh = max(1, round(h * escala))
    nw = max(1, round(w * escala))
    canvas = np.zeros((L, L, 3), dtype=np.uint8)
    y, x = (L - nh) // 2, (L - nw) // 2
    canvas[y:y + nh, x:x + nw] = cv2.resize(
        frame, (nw, nh), interpolation=cv2.INTER_AREA
    )
    return canvas


def detectar_y_dibujar(frame):
    """Dibuja articulaciones, conexiones y caja alrededor de la mano."""
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    rgb.flags.writeable = False
    resultado = manos.process(rgb)
    rgb.flags.writeable = True

    caja = None
    if resultado.multi_hand_landmarks:
        alto, ancho = frame.shape[:2]
        for landmarks in resultado.multi_hand_landmarks:
            # Esqueleto: 21 puntos y conexiones entre articulaciones.
            mp_dibujo.draw_landmarks(
                frame,
                landmarks,
                mp_manos.HAND_CONNECTIONS,
                mp_estilos.get_default_hand_landmarks_style(),
                mp_estilos.get_default_hand_connections_style(),
            )

            xs = [p.x * ancho for p in landmarks.landmark]
            ys = [p.y * alto for p in landmarks.landmark]
            x_min, x_max = min(xs), max(xs)
            y_min, y_max = min(ys), max(ys)

            # Margen del 25 % para no cortar dedos ni muñeca.
            margen_x = max(12, int((x_max - x_min) * 0.25))
            margen_y = max(12, int((y_max - y_min) * 0.25))
            x1 = max(0, int(x_min) - margen_x)
            y1 = max(0, int(y_min) - margen_y)
            x2 = min(ancho - 1, int(x_max) + margen_x)
            y2 = min(alto - 1, int(y_max) + margen_y)
            caja = (x1, y1, x2, y2)

            # Caja delimitadora ROI (solo visual en esta versión).
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 220, 255), 2)
            cv2.putText(
                frame, "ROI - MANO", (x1, max(25, y1 - 10)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 220, 255), 2,
            )
            break

    return frame, caja


def mostrar(frame, texto):
    vista = cv2.flip(frame, 1)  # efecto espejo solo para la visualización
    cv2.putText(
        vista, texto, (15, 35), cv2.FONT_HERSHEY_SIMPLEX,
        0.7, (0, 255, 0), 2, cv2.LINE_AA,
    )
    cv2.imshow("Reconocimiento de gestos - mano y ROI", vista)
    return cv2.waitKey(1) & 0xFF


cap = cv2.VideoCapture(0)
if not cap.isOpened():
    manos.close()
    raise RuntimeError("No se puede abrir la cámara. Comprueba que no esté siendo usada por otra aplicación.")

resultado_texto = "ESPACIO: grabar | ESC: salir | Caja amarilla: ROI"

try:
    while True:
        ok, frame = cap.read()
        if not ok:
            break

        # Conservar la imagen original para el modelo
        frame_original = frame.copy()

        # Crear una copia exclusivamente para visualizar MediaPipe
        frame_visual, caja = detectar_y_dibujar(frame.copy())

        estado = "MANO DETECTADA" if caja else "BUSCANDO MANO..."

        cv2.putText(
    frame_visual,
    estado,
    (15, 68),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.6,
    (255, 255, 255),
    2,
    cv2.LINE_AA
)

        tecla = mostrar(frame_visual, resultado_texto)

        if tecla == 27:
            break
        if tecla != 32:
            continue

        # Fase neutra: se mantiene el protocolo original.
        inicio = time.perf_counter()
        while time.perf_counter() - inicio < 3:
            ok, frame = cap.read()
            if not ok:
                break
            frame, caja = detectar_y_dibujar(frame)
            restante = 3 - int(time.perf_counter() - inicio)
            mostrar(frame, f"FASE NEUTRA: {restante}s")

        # Captura de secuencia. IMPORTANTE: se conserva la imagen completa
        # como entrada del modelo, igual que en app_local.py original.
        frames, tiempos = [], []
        inicio = time.perf_counter()
        while (t := time.perf_counter() - inicio) <= DUR:
            ok, frame = cap.read()
            if not ok:
                break

            # Imagen limpia para el modelo
            frame_original = frame.copy()

            # Imagen anotada para la webcam
            frame_visual, caja = detectar_y_dibujar(frame.copy())

            frames.append(
                cv2.cvtColor(
                    letterbox(frame_original),
                    cv2.COLOR_BGR2RGB
                            )
                        )
            tiempos.append(t)

            if t < meta["FIN_NEUTRA"]:
                fase = "NEUTRA"
            elif t < meta["FIN_TRANSICION"]:
                fase = "FORMA EL GESTO"
            else:
                fase = "MANTEN EL GESTO"
            mostrar(frame, fase)

        if len(frames) < meta["MIN_FRAMES"]:
            resultado_texto = "Pocos frames: comprueba la cámara e inténtalo otra vez"
            continue

        t0 = time.perf_counter()
        tiempos = np.array(tiempos) - tiempos[0]
        indices = [
            int(np.argmin(np.abs(tiempos - objetivo)))
            for objetivo in np.linspace(0, DUR, T)
        ]
        tensor = torch.from_numpy(
            np.stack([frames[i] for i in indices]).transpose(0, 3, 1, 2).copy()
        ).float()
        tensor = ((tensor / 255.0 - 0.5) / 0.5).unsqueeze(0)

        with torch.no_grad():
            probabilidades = modelo(tensor).softmax(1)[0].numpy()

        ms = (time.perf_counter() - t0) * 1000
        orden = np.argsort(probabilidades)[::-1]
        predicha = CLASES[int(orden[0])]
        confianza = float(probabilidades[orden[0]])
        print("Probabilidades:", {
            clase: round(float(valor), 3)
            for clase, valor in zip(CLASES, probabilidades)
        }, f"| Inferencia: {ms:.0f} ms")

        resultado_texto = f"{predicha.upper()} - {confianza:.1%} | {ms:.0f} ms"

finally:
    cap.release()
    manos.close()
    cv2.destroyAllWindows()
