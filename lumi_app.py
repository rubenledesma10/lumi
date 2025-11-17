# ====================================================================
# LUMI - PROTOTIPO HACKATHON EDU TECH MENDOZA 2025
# V5.0: Mejoras de Accesibilidad, Tips Matemáticos y Desafío 360
# ====================================================================
import os
import streamlit as st
import pandas as pd
import time
import random
import google.generativeai as genai

LOGO_PATH = os.path.join("assets", "logo.jpeg")

# --- A. DATOS ESTÁTICOS (SIMULACIÓN DE BASE DE DATOS) ---
ESTUDIANTE_DATA = {
    "nombre": "Estudiante Prueba",
    "progreso_lectura": 75,
    "errores_matematicos": 5,
    "insignias": ["Lector Inicial", "Matemático Básico", "Colaborador"],
}

ALUMNOS_CURSO = [
    "Estudiante Prueba",
    "Javier S.",
    "Ana C.",
    "Lucía M.",
    "Marco V.",
    "Sofía P.",
]

MATHEMATICS_PROBLEMS = [
    {
        "titulo": "Ecuación Lineal Básica",
        "consigna": "Resolver la ecuación: 3x - 5 = 7x + 3",
        "tip": (
            "Pensá en una ecuación más simple, por ejemplo: 2x + 1 = 5.\n"
            "¿Qué harías primero para dejar sola la 'x'? Anotá esos pasos con esa ecuación más fácil\n"
            "y después intentá aplicar la misma lógica a 3x - 5 = 7x + 3."
        ),
        "resultado_correcto": "-2",
    },
    {
        "titulo": "Ecuación con Fracción (Nivel 2)",
        "consigna": "Resolver la ecuación: (x / 2) + 4 = 10",
        "tip": (
            "Imaginá que tuvieras algo como x/2 = 6.\n"
            "¿Qué operación tendrías que hacer con el 2 para que desaparezca el denominador?\n"
            "Luego pensá: si además hay un + 4, ¿qué tendría que pasar con ese 4\n"
            "antes de quedarte solo con la fracción?"
        ),
        "resultado_correcto": "12",
    },
    {
        "titulo": "Ecuación Cuadrática Simple (Despeje)",
        "consigna": "Resolver la ecuación: x² - 9 = 0 (considera solo la respuesta positiva)",
        "tip": (
            "Primero mirá solo la parte x² y el 9: pensá en la pregunta\n"
            "'¿qué número multiplicado por sí mismo da 9?'.\n"
            "Antes de eso, intentá reescribir la ecuación de forma parecida a x² = 9.\n"
            "Hacé ese paso con cuidado y luego probá distintos valores para x."
        ),
        "resultado_correcto": "3",
    },
    {
        "titulo": "Operaciones Combinadas Simples",
        "consigna": "Calcular el valor de 'y' en: 5 * (y + 2) = 35",
        "tip": (
            "Probá inventar una ecuación parecida con números más fáciles,\n"
            "por ejemplo: 3 * (y + 1) = 9.\n"
            "Pensá qué valor de y hace que se cumpla eso, y fijate qué hiciste con el 3\n"
            "y con el número que está dentro del paréntesis. Después intentá hacer algo similar\n"
            "con 5 * (y + 2) = 35."
        ),
        "resultado_correcto": "5",
    },
]


TEXTO_LECTURA_AI = (
    "La Nueva Secundaria 360 en Mendoza impulsa una transformación centrada en el "
    "desarrollo integral del estudiante, enfocándose en competencias clave y "
    "metodologías activas como el Aprendizaje Basado en Proyectos."
)

# --------------------------------------------------------------------
# B. FUNCIONES DE ACCESIBILIDAD Y ESTILO
# --------------------------------------------------------------------


def get_custom_css(font_choice, theme_mode, minimalist_mode, font_size):
    """
    Genera CSS personalizado para:
    - Fuente (Arial / Verdana / OpenDyslexic)
    - Tamaño (Pequeño / Mediano / Grande)
    - Tema (Claro / Oscuro / Alto contraste)
    - Modo minimalista
    """

    css = ""

    # ----------------------
    # 1) FUENTE
    # ----------------------
    if font_choice == "Verdana":
        base_font_family = "Verdana, sans-serif"
    elif font_choice == "OpenDyslexic":
        # Import real OpenDyslexic font from CDN
        css += "@import url('https://fonts.cdnfonts.com/css/open-dyslexic');\n"
        base_font_family = "'Open-Dyslexic', Arial, sans-serif"
    else:
        base_font_family = "Arial, sans-serif"

    # ----------------------
    # 2) TAMAÑO DE FUENTE
    # ----------------------
    if font_size == "Pequeño":
        base_font_size = "14px"
    elif font_size == "Grande":
        base_font_size = "18px"
    else:
        base_font_size = "16px"

    # ----------------------
    # 3) COLORES SEGÚN TEMA
    # ----------------------
    if theme_mode == "Oscuro":
        bg_main = "#121212"
        text_main = "#FFFFFF"
        sidebar_bg = "#1E1E1E"
        sidebar_text = "#FFFFFF"
        input_bg = "#202020"
        border_color = "#444444"
        button_bg = "#333333"
        button_border = "#555555"
        alert_bg = "#1E1E1E"
        alert_text = "#FFFFFF"
        accent = "#4CAF50"
    elif theme_mode == "Alto contraste":
        bg_main = "#000000"
        text_main = "#FFFFFF"
        sidebar_bg = "#000000"
        sidebar_text = "#FFFFFF"
        input_bg = "#000000"
        border_color = "#FFFFFF"
        button_bg = "#000000"
        button_border = "#FFFFFF"
        alert_bg = "#CCCCCC"
        alert_text = "#000000"
        accent = "#FFFF00"  # amarillo fuerte para botones
    else:  # Claro
        bg_main = "#FAFAFA"
        text_main = "#212121"
        sidebar_bg = "#FFFFFF"
        sidebar_text = "#212121"
        input_bg = "#FFFFFF"
        border_color = "#CCCCCC"
        button_bg = "#4CAF50"
        button_border = "#4CAF50"
        alert_bg = "#F5F5F5"
        alert_text = "#212121"
        accent = "#4CAF50"

    # ----------------------
    # 4) CSS BASE
    # ----------------------
        # ----------------------
    # 4) CSS BASE
    # ----------------------
    css += f"""
    /* Layout general */
    .stApp {{
        background-color: {bg_main} !important;
        color: {text_main} !important;
        font-family: {base_font_family};
        font-size: {base_font_size} !important;
    }}

    section[data-testid="stSidebar"] {{
        background-color: {sidebar_bg} !important;
        color: {sidebar_text} !important;
    }}

    /* Títulos */
    h1, h2, h3, h4 {{
        color: {text_main} !important;
        font-family: {base_font_family};
    }}
    h1 {{ font-size: calc({base_font_size} * 1.9) !important; }}
    h2 {{ font-size: calc({base_font_size} * 1.6) !important; }}
    h3 {{ font-size: calc({base_font_size} * 1.3) !important; }}
    h4 {{ font-size: calc({base_font_size} * 1.15) !important; }}

    /* Texto común */
    p, li, label, span, small,
    .stMarkdown, .stCaption,
    .stTextInput > div > div > input,
    .stTextArea > div > textarea,
    .stSelectbox > div[role="button"],
    .stRadio, .stCheckbox,
    .stMetric > div > div > div {{
        color: {text_main} !important;
        font-size: {base_font_size} !important;
        font-family: {base_font_family};
    }}
    ...
    

    /* Inputs */
    .stTextInput > div > div > input,
    .stTextArea > div > textarea,
    .stSelectbox > div[role="button"] {{
        background-color: {input_bg} !important;
        border: 1px solid {border_color} !important;
        border-radius: 4px;
        color: {text_main} !important;
    }}

    /* File uploader (zona de arrastrar archivo) */
    .stFileUploader div[data-testid="stFileDropzone"] {{
        background-color: {input_bg} !important;
        color: {text_main} !important;
        border: 1px solid {border_color} !important;
        border-radius: 4px;
    }}
    .stFileUploader div[data-testid="stFileDropzone"] section {{
        background-color: {input_bg} !important;
        color: {text_main} !important;
    }}

    /* Desplegables (lista de opciones de selectbox) */
    div[role="listbox"],
     ul[role="listbox"] {{
        background-color: {input_bg} !important;
        color: {text_main} !important;
    }}
    div[role="option"] > div,
     li[role="option"] {{
        background-color: {input_bg} !important;
        color: {text_main} !important;
    }}

    /* Botones */
    .stButton>button {{
        background-color: {button_bg} !important;
        color: {text_main} !important;
        border-radius: 6px;
        border: 1px solid {button_border} !important;
        box-shadow: 1px 1px 5px rgba(0,0,0,0.1);
        transition: all 0.2s ease-in-out;
        font-weight: bold;
    }}
    .stButton>button:hover {{
        background-color: {accent}33 !important; /* un poco más claro/tono */
    }}

    /* Alertas / info boxes */
    .stAlert, .stInfo, .stSuccess, .stWarning, .stError {{
        background-color: {alert_bg} !important;
        color: {alert_text} !important;
        border-color: {border_color} !important;
    }}

    /* Tabs / radio de navegación principal: acento */
    div[data-testid="stRadio"] label > div > div:nth-child(2) {{
        background-color: {accent} !important;
    }}

    /* Sidebar con padding cómodo */
    section[data-testid="stSidebar"] > div {{
        padding-top: 1.0rem;
    }}
    """

    # ----------------------
    # 5) Ajustes extra para dislexia (espaciado)
    # ----------------------
    if font_choice == "OpenDyslexic":
       css += """
        .stApp, .stApp * {
            letter-spacing: 0.08em;
            line-height: 1.6;
        }
        """

    # ----------------------
    # 6) Caja de explicación del desafío (colores adaptados al tema claro/oscuro)
    # ----------------------
    if theme_mode == "Claro":
        challenge_bg = "#E8F5E9"
        challenge_text = "#388E3C"
        challenge_border = "#4CAF50"
    else:
        challenge_bg = "#1E1E1E"
        challenge_text = "#81C784"
        challenge_border = "#81C784"

    css += f"""
    .challenge-explanation {{
        background-color: {challenge_bg};
        color: {challenge_text};
        border-left: 5px solid {challenge_border};
        padding: 10px;
        border-radius: 4px;
        margin-bottom: 1rem;
        font-size: 1.05rem;
    }}
    """

    # ----------------------
    # 7) Modo minimalista
    # ----------------------
    if minimalist_mode:
        css += """
        .stButton>button {
            box-shadow: none !important;
            border-radius: 4px !important;
        }
        div[data-testid="stExpander"],
        .stAlert,
        .stDataFrame,
        .stMetric {
            box-shadow: none !important;
            border: 1px solid #DDDDDD !important;
            border-radius: 4px !important;
        }
        """

    # ----------------------
    # 8) Ajustes especiales SOLO para modo CLARO
    #    (fuerzan fondo claro en uploader y popover de selectbox)
    # ----------------------
        # 8) Ajustes especiales SOLO para modo CLARO
    #    (fuerzan fondo claro en uploader y popover de selectbox)
    if theme_mode == "Claro":
        css += """
        /* Fondo claro para el área de subida de archivos */
        [data-testid="stFileUploaderDropzone"] {
            background-color: #FFFFFF !important;
            border: 1px solid #CCCCCC !important;
            color: #212121 !important;
        }
        [data-testid="stFileUploaderDropzone"] * {
            color: #212121 !important;
        }

        /* Botón 'Browse files' dentro del uploader */
        .stFileUploader button[kind="secondary"],
        .stFileUploader button {
            background-color: #4CAF50 !important;
            color: #FFFFFF !important;
            border: 1px solid #4CAF50 !important;
        }
        .stFileUploader button[kind="secondary"]:hover,
        .stFileUploader button:hover {
            background-color: #43A047 !important;
            color: #FFFFFF !important;
        }

        /* Menú desplegable de los selectbox (incluye Fuente) en modo claro */
        div[data-baseweb="popover"] {
            background-color: #FFFFFF !important;
        }
        div[data-baseweb="popover"] * {
            color: #212121 !important;
        }
        div[data-baseweb="popover"] [role="listbox"],
        div[data-baseweb="popover"] [role="listbox"] li {
            background-color: #FFFFFF !important;
            color: #212121 !important;
        }
        div[data-baseweb="popover"] [role="listbox"] li:hover {
            background-color: #E0F2F1 !important;
            color: #212121 !important;
        }
        """


    # Devolvemos TODO envuelto en un solo <style>
    return f"<style>{css}</style>"



# --------------------------------------------------------------------
# C. FUNCIONES GEMINI / LÓGICA IA
# --------------------------------------------------------------------


def get_random_math_problem():
    return random.choice(MATHEMATICS_PROBLEMS)


def init_math_problem():
    st.session_state["current_math_problem"] = get_random_math_problem()
    st.session_state["res_mate"] = ""
    st.session_state["show_math_tip"] = False    # indica si mostrar tip
    st.session_state["math_feedback_message"] = None


def get_gemini_model():
    api_key = None
    model_name = "gemini-2.5-flash"

    try:
        api_key = st.secrets.get("GEMINI_API_KEY", None)
    except Exception:
        api_key = None

    if not api_key:
        api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return None

    try:
        if "GEMINI_MODEL" in st.secrets:
            model_name = st.secrets["GEMINI_MODEL"]
    except Exception:
        pass

    genai.configure(api_key=api_key)
    return genai.GenerativeModel(model_name)


def get_gemini_copilot_response(prompt: str) -> str:
    model = get_gemini_model()
    if model is None:
        return "⚠️ No se encontró una API key de Gemini. Configúrala en st.secrets['GEMINI_API_KEY'] o como variable de entorno."

    system_instructions = """
Eres un asistente educativo de IA llamado Lumi, especializado en la Nueva Secundaria 360 de Mendoza.
Tu objetivo es:
- Acompañar y orientar a docentes.
- Proponer ideas de actividades, estrategias, consignas y formas de evaluación.
- Dar ejemplos concretos, paso a paso.
- No hagas el trabajo completo por el docente (no des resoluciones completas de exámenes).
- Usa un tono cercano, profesional y claro.

Responde SIEMPRE en español.
"""

    try:
        response = model.generate_content(
            [system_instructions, f"Docente: {prompt}\n\nResponde como Lumi, tu copiloto para el aula."]
        )
        return (response.text or "").strip() or "No pude generar una respuesta en este momento. Intenta reformular tu consulta."
    except Exception as e:
        return f"⚠️ Ocurrió un error al llamar a Gemini: {e}"


# --- NUEVO: DETECTOR DE TEXTO GENERADO POR IA (ORIENTATIVO) ---
def get_gemini_ai_text_detector(student_text: str) -> str:
    """
    Estima si un texto parece escrito principalmente por IA, por un humano o mixto.
    - Si hay API key de Gemini, usa un clasificador con IA.
    - Si no hay IA disponible, usa reglas simples como fallback.

    IMPORTANTE: Es solo una estimación, puede equivocarse.
    """
    txt = (student_text or "").strip()
    if not txt:
        return "No se recibió texto para analizar."

    lower = txt.lower()
    palabras = txt.split()
    word_count = len(palabras)

    # -------------------------
    # 1) HEURÍSTICAS SIMPLES (para usar como pistas y fallback)
    # -------------------------
    score = 0
    motivos_heuristicos = []

    # a) Texto largo y muy formal → suele ser sospechoso de IA
    if word_count > 160:
        score += 1
        motivos_heuristicos.append("El texto es bastante extenso y sostenido en un tono formal.")

    # b) Casi sin primera persona → suena menos personal
    if not any(p in lower for p in [" yo ", " nosotros ", " nosotras ", " mi ", " nuestra ", " nuestro "]):
        score += 1
        motivos_heuristicos.append("Casi no usa primera persona ni referencias personales del estudiante.")

    # c) Conectores muy académicos
    conectores_formales = [
        "en conclusión",
        "en resumen",
        "por otro lado",
        "por lo tanto",
        "en definitiva",
        "en síntesis",
    ]
    if any(c in lower for c in conectores_formales):
        score += 1
        motivos_heuristicos.append("Usa varios conectores muy formales típicos de textos académicos pulidos.")

    # d) Frases muy genéricas típicas de IA
    if any(frase in lower for frase in ["es muy importante destacar", "es importante mencionar", "es fundamental señalar"]):
        score += 1
        motivos_heuristicos.append("Incluye frases muy genéricas que se repiten en textos generados por IA.")

    # -------------------------
    # 2) SI NO HAY GEMINI → FALLBACK HEURÍSTICO
    # -------------------------
    model = get_gemini_model()
    if model is None:
        if score >= 2:
            veredicto = "Probablemente IA"
        elif score == 1:
            veredicto = "Mixto o dudoso"
        else:
            veredicto = "Probablemente humano"

        motivos_texto = "\n- " + "\n- ".join(motivos_heuristicos) if motivos_heuristicos else "\n- El texto no presenta rasgos muy claros."

        return (
            f"**Veredicto (estimación):** {veredicto}\n\n"
            f"**Motivos (reglas simples):**{motivos_texto}\n\n"
            "_Nota: No hay IA conectada para el análisis fino. Esto es solo una orientación y puede equivocarse._"
        )

    # -------------------------
    # 3) CLASIFICACIÓN CON GEMINI
    # -------------------------
    system_instructions = """
Eres un asistente que ayuda a docentes a estimar si un texto fue escrito con ayuda de IA.

TU FORMATO DE RESPUESTA DEBE SER SIEMPRE:

LÍNEA 1: una sola palabra en MAYÚSCULAS, una de estas tres:
- IA
- HUMANO
- MIXTO

DESPUÉS de la primera línea, continúa con:

## Explicación
- 2 o 3 frases explicando por qué crees que es IA, HUMANO o MIXTO
- Menciona si el texto suena muy pulido, muy genérico, muy personal, con errores, etc.

## Capacidades observadas
- Lista de 2 o 3 capacidades o competencias que se ven en el texto
  (por ejemplo: organización de ideas, vocabulario técnico, pensamiento crítico, claridad, etc.)

## Preguntas sugeridas para el docente
- 2 o 3 preguntas que el docente podría hacerle al estudiante
  para verificar si realmente entiende lo que escribió.

NO uses porcentajes de probabilidad.
No digas que eres un modelo de lenguaje.
Responde SIEMPRE en español.
"""

    pistas = "\n- " + "\n- ".join(motivos_heuristicos) if motivos_heuristicos else "\n- Sin pistas heurísticas claras."

    try:
        response = model.generate_content(
            [
                system_instructions,
                (
                    "Pistas heurísticas (no son obligatorias, solo señales):\n"
                    f"{pistas}\n\n"
                    "Texto del estudiante a analizar:\n\n"
                    f"{txt}\n\n"
                    "Recuerda respetar el FORMATO de respuesta indicado."
                ),
            ]
        )
        raw = (response.text or "").strip()
        if not raw:
            raise RuntimeError("Respuesta vacía de Gemini")

        # Parsear primera línea como etiqueta
        lines = [l for l in raw.splitlines() if l.strip() != ""]
        label_line = lines[0].strip().upper() if lines else ""
        etiqueta = None

        if "MIXTO" in label_line:
            etiqueta = "MIXTO"
        elif label_line == "IA" or ("IA" in label_line and "HUMANO" not in label_line):
            etiqueta = "IA"
        elif label_line == "HUMANO":
            etiqueta = "HUMANO"

        # Si no se pudo interpretar bien la etiqueta, usar heurísticas
        if etiqueta is None:
            if score >= 2:
                etiqueta = "IA"
            elif score == 1:
                etiqueta = "MIXTO"
            else:
                etiqueta = "HUMANO"

        if etiqueta == "IA":
            veredicto_legible = "Texto generado principalmente por IA"
        elif etiqueta == "HUMANO":
            veredicto_legible = "Texto escrito principalmente por un humano"
        else:
            veredicto_legible = "Mixto (posible combinación de IA y edición humana)"

        cuerpo = "\n".join(lines[1:]).strip() if len(lines) > 1 else ""
        if not cuerpo:
            cuerpo = (
                "No se pudo generar una explicación detallada, pero se sugiere tomar el veredicto "
                "como una estimación aproximada y conversar con el estudiante."
            )

    except Exception as e:
        # Si falla Gemini, volvemos al comportamiento heurístico
        if score >= 2:
            veredicto_legible = "Texto generado principalmente por IA (estimación por reglas simples)"
        elif score == 1:
            veredicto_legible = "Mixto o dudoso (estimación por reglas simples)"
        else:
            veredicto_legible = "Texto escrito principalmente por un humano (estimación por reglas simples)"

        motivos_texto = "\n- " + "\n- ".join(motivos_heuristicos) if motivos_heuristicos else "\n- El texto no presenta rasgos muy claros."
        cuerpo = (
            f"⚠️ Hubo un problema al usar Gemini para explicar el análisis.\n"
            f"Detalle técnico: {e}\n\n"
            f"**Motivos (reglas simples):**{motivos_texto}\n\n"
            "Recomendación: complementá esto con una breve devolución oral o preguntas al estudiante."
        )

    return (
        f"**Veredicto (estimación):** {veredicto_legible}\n\n"
        f"{cuerpo}\n\n"
        "_Recordá: esta herramienta es solo orientativa. Puede equivocarse tanto con textos de IA como con textos humanos._"
    )

def get_lumi_guide_response(user_query: str) -> str:
    """
    Guía asistida con IA para usar Lumi (funciones básicas).
    Detecta algunas intenciones frecuentes y, si no reconoce nada,
    usa Gemini como fallback para dar una explicación corta y clara.
    """
    texto = user_query.lower()

    # 1) Cargar / subir notas
    if "nota" in texto or "calificacion" in texto or "calificación" in texto:
        return (
            "🧮 **Cómo cargar notas (competencias) en Lumi:**\n\n"
            "1. Ve al panel **Docente** y entra a la pestaña **'🗓️ Gestión de Aula'**.\n"
            "2. Elegí la **fecha**, la **materia** y el **curso**.\n"
            "3. En *Tipo de Registro*, seleccioná **'Notas (Competencias)'**.\n"
            "4. En **'Alumno a registrar'**, elegí al estudiante.\n"
            "5. Usá el **slider** para definir la nota de la competencia 'Resolución de Problemas'.\n"
            "6. Escribí, si querés, una **observación** formativa.\n"
            "7. Hacé clic en **'Guardar Registro de Nota (Simulado)'** para registrar la nota.\n"
        )

    # 2) Registrar asistencia
    if "asistencia" in texto or "presente" in texto or "ausente" in texto or "faltas" in texto:
        return (
            "📋 **Cómo registrar asistencia en Lumi:**\n\n"
            "1. Ve al panel **Docente** y entra a **'🗓️ Gestión de Aula'**.\n"
            "2. Elegí la **fecha**, la **materia** y el **curso**.\n"
            "3. En *Tipo de Registro*, seleccioná **'Asistencia'**.\n"
            "4. Te aparecerá la lista de estudiantes. Para cada uno, marcá el estado: "
            "**Presente, Ausente, Tardanza o Justificado**.\n"
            "5. Si lo necesitás, agregá una **observación** breve.\n"
            "6. Al final, hacé clic en **'Guardar asistencia del curso (Simulado)'**.\n"
        )

    # 3) Registrar tareas
    if "tarea" in texto or "trabajo práctico" in texto or "tp" in texto or "guia" in texto or "guía" in texto:
        return (
            "📚 **Cómo registrar tareas en Lumi:**\n\n"
            "1. Ve al panel **Docente** y entra a **'🗓️ Gestión de Aula'**.\n"
            "2. Elegí la **fecha**, la **materia** y el **curso**.\n"
            "3. En *Tipo de Registro*, seleccioná **'Tareas'**.\n"
            "4. En **'Alumno a registrar'**, elegí al estudiante.\n"
            "5. Elegí el **tipo de tarea** (Trabajo Práctico, Guía de ejercicios, Proyecto ABP u Otra).\n"
            "6. Marcá si la tarea fue **entregada** y si estuvo **en tiempo y forma**.\n"
            "7. Escribí un **feedback breve** si querés.\n"
            "8. Hacé clic en **'Guardar Registro de Tarea (Simulado)'**.\n"
        )

    # 4) Ver reportes automáticos
    if "reporte" in texto or "reportes" in texto or "trayectoria" in texto or "seguimiento" in texto:
        return (
            "📊 **Cómo ver reportes automáticos de los estudiantes:**\n\n"
            "1. Ve al panel **Docente**.\n"
            "2. En las pestañas de arriba, entra a **'📊 Reportes Automáticos'**.\n"
            "3. Allí verás una tabla con: Fluidez Lectora, Tasa de Error Matemático y si requiere acompañamiento.\n"
            "4. Podés usar esos datos para decidir a quiénes acompañar en Lectura o Matemática.\n"
        )

    # 5) Rúbricas y desafíos 360
    if "rubrica" in texto or "rúbrica" in texto or "360" in texto or "desafio" in texto or "desafío" in texto:
        return (
            "💡 **Cómo generar una rúbrica o un desafío 360 con IA:**\n\n"
            "1. Ve al panel **Docente** y entra a la pestaña **'💡 Diseño Curricular 360'**.\n"
            "2. En **'Tema del Proyecto'**, escribe el contenido (por ejemplo, 'Ciclo del agua').\n"
            "3. En **'Competencias a Evaluar'**, escribe competencias como *Pensamiento crítico, Colaboración*.\n"
            "4. Haz clic en **'Generar Borrador de Rúbrica (IA)'**.\n"
            "5. Lumi te mostrará una tabla base de rúbrica. Podés adaptarla a tu realidad de aula.\n"
        )

    # 6) Modo foco / accesibilidad
    if "accesibilidad" in texto or "tdah" in texto or "autismo" in texto or "foco" in texto:
        return (
            "🧠 **Cómo usar el modo foco TDAH / Autismo y accesibilidad:**\n\n"
            "1. Abre el **sidebar** (barra lateral izquierda) de Lumi.\n"
            "2. En **'Tipografía'**, elige la fuente (por ejemplo, *OpenDyslexic* para dislexia).\n"
            "3. Ajusta el **tamaño de fuente** y el **tema** (Claro, Oscuro o Alto contraste).\n"
            "4. Activa la casilla **'Modo foco TDAH / Autismo (una cosa por vez)'**.\n"
            "5. En la vista de Estudiante, aparecerán checklists y pasos cortos para organizarse mejor.\n"
        )

    # Si no se detecta nada específico, usamos Gemini como guía genérica
    model = get_gemini_model()
    if model is None:
        return (
            "Soy **Lumi, tu guía asistida**. Puedo ayudarte con cosas como:\n\n"
            "- Cómo **cargar notas**.\n"
            "- Cómo **registrar asistencia**.\n"
            "- Cómo **registrar tareas**.\n"
            "- Cómo ver **reportes automáticos**.\n"
            "- Cómo generar una **rúbrica 360**.\n\n"
            "Probá preguntarme algo como: *'¿Cómo registro asistencia de mi curso?'*"
        )

    system_instructions = """
Eres Lumi, la guía asistida de la plataforma Lumi (Hackathon Edu Tech Mendoza).
Tu rol es explicar en pasos simples cómo usar las funciones de la app:

- Reportes Automáticos
- Gestión de Aula (Notas, Asistencia, Tareas)
- Copiloto IA
- Diseño Curricular 360
- Opciones de accesibilidad en el sidebar

Responde SIEMPRE en español, en 4-6 pasos claros, en tono cercano y concreto.
No inventes secciones nuevas que la app no tiene.
"""

    try:
        response = model.generate_content(
            [
                system_instructions,
                f"Docente pregunta: {user_query}\n\nExplica en pasos simples cómo hacerlo dentro de Lumi.",
            ]
        )
        texto_resp = (response.text or "").strip()
        if not texto_resp:
            return "No pude generar una respuesta ahora. Probá reformular la pregunta o preguntar algo como: '¿Cómo subo notas?'."
        return texto_resp
    except Exception as e:
        return (
            "⚠️ Hubo un problema al usar la IA para responder tu pregunta.\n\n"
            "Mientras tanto, probá preguntarme algo concreto como:\n"
            "- Cómo cargar notas\n"
            "- Cómo registrar asistencia\n"
            "- Cómo registrar tareas\n"
            "- Cómo ver reportes automáticos\n"
        )


# --- NUEVO: feedback REAL de IA para el desafío 360 (ABP) ---
def get_gemini_challenge_feedback(user_proposal: str) -> str:
    """
    Usa Gemini para analizar la propuesta del estudiante sobre el Desafío 360 (ABP).
    Si no hay API key o falla la llamada, vuelve al texto simulado original.
    """
    model = get_gemini_model()
    if model is None:
        # Fallback: versión simulada original
        if "trabajo en equipo" in user_proposal.lower() and "evaluacion continua" in user_proposal.lower():
            return """
> **Feedback de Gemini (Simulado):** ¡Excelente trabajo! Has capturado la esencia de la **Secundaria 360** al priorizar el trabajo en equipo y la evaluación continua. Fundamental para la adquisición de competencias.

> **Sugerencia de Gemini:** Integra la **alfabetización digital** en la fase de investigación, ya que la Secundaria 360 promueve el uso crítico de tecnologías.
            """
        else:
            return """
> **Feedback de Gemini (Simulado):** Tu propuesta es un buen punto de partida. Enfócate en **metodologías activas** y la evaluación como un proceso integral.

> **Sugerencia de Gemini:** Explora cómo el **Aprendizaje Basado en Proyectos (ABP)** podría estructurar el proyecto y fortalecer el desarrollo de competencias transversales.
            """

    system_instructions = """
Eres Lumi, un asistente de IA para estudiantes de la Nueva Secundaria 360 de Mendoza.
Vas a leer la propuesta de un/una estudiante sobre un proyecto de Aprendizaje Basado en Proyectos (ABP).

Tu tarea es devolver un feedback en 3 bloques claros:
1) Fortalezas de la propuesta (qué está bien, con ejemplos concretos).
2) Aspectos a mejorar (qué falta o está poco claro).
3) Pequeñas sugerencias de mejora (2 o 3 ideas concretas, realistas y en lenguaje sencillo).

No escribas un proyecto nuevo completo. No reemplaces la voz del estudiante.
Solo comenta y mejora lo que ya escribió, con un tono cercano, motivador y respetuoso.
Responde SIEMPRE en español.
"""

    try:
        response = model.generate_content(
            [
                system_instructions,
                f"Propuesta del estudiante:\n\n{user_proposal}\n\nDa el feedback siguiendo la estructura pedida.",
            ]
        )
        texto = (response.text or "").strip()
        if not texto:
            return "No pude generar una respuesta en este momento. Intenta reformular tu propuesta o vuelve a intentar más tarde."
        return texto
    except Exception as e:
        # Fallback a simulación si falla la llamada real
        return f"⚠️ Ocurrió un error al llamar a Gemini para el desafío 360: {e}"


def get_gemini_math_error_analysis(consigna: str, user_answer: str, correct_answer: str) -> str:
    """
    Devuelve un feedback orientador, sin explicar la resolución paso a paso.
    Usa preguntas, ejemplos parecidos y chequeo con reemplazo.
    """
    # Caso típico de error de signo en la primera ecuación (3x - 5 = 7x + 3)
    if user_answer in ["2", "2.0", "+2"]:
        return (
            "🔍 **Pista de Lumi (IA, sin solución directa):**\n\n"
            "- Probá reemplazar tu resultado en la ecuación original y fijate si se cumple:\n"
            f"  {consigna}\n"
            "- Si NO se cumple, mirá especialmente qué pasa con los **signos** cuando movés términos "
            "de un lado al otro del `=`.\n"
            "- Como práctica, inventá una ecuación más simple, por ejemplo `x - 3 = 1`, "
            "y fijate qué pasa si sumás o restás en ambos lados para dejar sola la x."
        )

    # Cualquier otro error (respuesta no vacía y distinta de la correcta)
    elif len(user_answer.strip()) > 0 and user_answer != correct_answer:
        return (
            "🤔 **Pista de Lumi (IA, sin decirte cómo se hace):**\n\n"
            "- Intentá separar el problema en **minipasos**. Por ejemplo:\n"
            "  1) Identificá qué parte de la ecuación querés dejar sola (¿la x, la fracción, el paréntesis?).\n"
            "  2) Inventá una ecuación parecida pero con números más chicos y probá qué harías ahí.\n"
            "  3) Probá reemplazar tu resultado en la ecuación original para ver si realmente la cumple.\n\n"
            "- Si no se cumple, mirá qué operación hiciste primero: ¿sumaste, restaste, multiplicaste o dividiste?\n"
            "  Probá cambiar el orden de las operaciones y ver qué pasa."
        )

    # Nada detectado (respuesta vacía o algo raro)
    else:
        return (
            "💡 **Lumi te sugiere:**\n\n"
            "- Escribí la ecuación en tu cuaderno y marcá con un color la parte que querés aislar.\n"
            "- Inventá un ejemplo parecido con números más simples, resolvelo, y después volvé al original.\n"
            "- Cuando tengas un resultado tentativo, **siempre** reemplazalo en la ecuación para ver si funciona."
        )


def get_gemini_reading_analysis(audio_file) -> str:
    time.sleep(3)
    return """
**Análisis de Fluidez Lectora (IA Gemini):**
* **Palabras por minuto (PPM):** 98 (Nivel aceptable para tu edad).
* **Errores de Pronunciación:** 2 (Detectado en las palabras "integral" y "competencias").
* **Pausas Innecesarias:** Se detectó una pausa excesiva después de la palabra "Mendoza".

**Feedback de Lumi:** Necesitas trabajar en la **modulación y el ritmo**. Practica leer la frase completa con una sola respiración para mejorar la fluidez y comprensión del texto.
"""


def get_gemini_tts_audio(text: str):
    st.info(f"🔊 **Reproduciendo (Simulado por IA):** '{text[:50]}...'")

# --------------------------------------------------------------------
# 1. CONFIGURACIÓN INICIAL / SESSION_STATE
# --------------------------------------------------------------------
if "math_feedback_message" not in st.session_state:
    st.session_state["math_feedback_message"] = None

# NUEVO: materiales que sube el docente para que el alumno los vea
if "materiales_aula" not in st.session_state:
    st.session_state["materiales_aula"] = []

if "user_role" not in st.session_state:
    st.session_state["user_role"] = "Visitante"
if "font_choice" not in st.session_state:
    st.session_state["font_choice"] = "Arial"
if "font_size" not in st.session_state:
    st.session_state["font_size"] = "Mediano"
if "theme_mode" not in st.session_state:
    st.session_state["theme_mode"] = "Claro"
if "minimalist_mode" not in st.session_state:
    st.session_state["minimalist_mode"] = False
# --- NUEVO: modo foco TDAH / Autismo ---
if "neuro_focus_mode" not in st.session_state:
    st.session_state["neuro_focus_mode"] = False
# ----------------------------------------
if "current_math_problem" not in st.session_state:
    init_math_problem()
if "show_math_tip" not in st.session_state:
    st.session_state["show_math_tip"] = False
if "recorded_audio" not in st.session_state:
    st.session_state["recorded_audio"] = False
if "math_feedback_message" not in st.session_state:
    st.session_state["math_feedback_message"] = None

st.set_page_config(
    page_title="Lumi - Dashboard",
    page_icon="assets/logo.jpeg", 
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------------------------
# 2. CABECERA + NAV PRINCIPAL
# --------------------------------------------------------------------
# --------------------------------------------------------------------
# 2. CABECERA + NAV PRINCIPAL
# --------------------------------------------------------------------

# --------------------------------------------------------------------
# 2. CABECERA + NAV PRINCIPAL
# --------------------------------------------------------------------

col_logo, col_title = st.columns([1, 5])

with col_logo:
    # CSS para hacer redondo el logo
    st.markdown(
        """
        <style>
        .lumi-logo img {
            border-radius: 50%;
            border: 2px solid #4CAF50;
            box-shadow: 0 0 8px rgba(0,0,0,0.15);
            object-fit: cover;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('<div class="lumi-logo">', unsafe_allow_html=True)
    st.image(LOGO_PATH, width=100)
    st.markdown('</div>', unsafe_allow_html=True)

with col_title:
    st.markdown(
        "<h1>Lumi: Tu Compañero de Aprendizaje Inteligente</h1>",
        unsafe_allow_html=True,
    )

role = st.radio(
    "**Seleccione su Rol/Vista:**",
    ("Estudiante", "Docente", "Visitante", "Términos y Privacidad"),
    key="role_selector_main",
    horizontal=True,
)


st.session_state["user_role"] = role

st.markdown("---")

# --------------------------------------------------------------------
# 3. PANEL DE ACCESIBILIDAD (SIDEBAR)  -> ACTUALIZA SESSION_STATE
# --------------------------------------------------------------------

with st.sidebar:
    st.header("⚙️ Accesibilidad y Configuración")
    st.caption("Personaliza la lectura según tus necesidades.")

    st.markdown("### Tipografía")
    st.session_state["font_choice"] = st.selectbox(
        "Fuente:",
        ["Arial", "Verdana", "OpenDyslexic"],
        index=["Arial", "Verdana", "OpenDyslexic"].index(
            st.session_state["font_choice"]
        ),
    )

    st.session_state["font_size"] = st.radio(
        "Tamaño de fuente:",
        ("Pequeño", "Mediano", "Grande"),
        index=("Pequeño", "Mediano", "Grande").index(st.session_state["font_size"]),
    )

    st.markdown("### Tema / Contraste")
    st.session_state["theme_mode"] = st.radio(
        "Elige el modo de visualización:",
        ("Claro", "Oscuro", "Alto contraste"),
        index=("Claro", "Oscuro", "Alto contraste").index(st.session_state["theme_mode"]),
    )

    st.session_state["minimalist_mode"] = st.checkbox(
        "Modo Minimalista (menos distracciones visuales)",
        value=st.session_state["minimalist_mode"],
    )

    # --- Apoyos específicos ---
    st.markdown("### Apoyos específicos")
    st.session_state["neuro_focus_mode"] = st.checkbox(
        "Modo foco TDAH / Autismo (una cosa por vez)",
        value=st.session_state.get("neuro_focus_mode", False),
    )

    st.markdown("### Lectura en voz alta (simulada)")
    tts_text = st.text_area(
        "Texto a leer por la IA:",
        "¡Bienvenido a Lumi! Aprender mejor, con IA.",
        key="tts_input",
        height=70,
    )
    if st.button("🔊 Reproducir Texto (IA)", key="btn_tts_sidebar"):
        get_gemini_tts_audio(tts_text)

# --------------------------------------------------------------------
# 4. APLICAR CSS DESPUÉS DE LEER CONFIGURACIÓN
# --------------------------------------------------------------------

st.markdown(
    get_custom_css(
        st.session_state["font_choice"],
        st.session_state["theme_mode"],
        st.session_state["minimalist_mode"],
        st.session_state["font_size"],
    ),
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------
# 5. VISTAS (ESTUDIANTE / DOCENTE / VISITANTE / T&C)
# --------------------------------------------------------------------


def student_view():
    st.markdown(
        f"<h2>👋 ¡Hola, {ESTUDIANTE_DATA['nombre']}! Tu Aprendizaje Personalizado</h2>",
        unsafe_allow_html=True,
    )
    st.caption("Foco en **competencias**, **inclusión** y **acompañamiento de trayectorias**.")

    # Mensaje general si está activado el modo foco
    if st.session_state.get("neuro_focus_mode", False):
        st.info(
            "🧠 Modo foco TDAH / Autismo activado: trabajá en pasos cortos, "
            "marcando lo que ya hiciste para no perderte."
        )

    # 👇 AHORA HAY 5 TABS (agregamos Materiales del Docente)
    tab_reading, tab_math, tab_challenge, tab_progress, tab_materiales = st.tabs(
        [
            "🗣️ Fluidez Lectora (IA)",
            "🔢 Refuerzo Matemático",
            "🔬 Desafío por Competencias (ABP)",
            "⭐ Mi Progreso",
            "📂 Materiales del Docente",
        ]
    )

    # --- Fluidez Lectora ---
    with tab_reading:
        st.subheader("Mejora de Fluidez y Comprensión Lectora")
        st.info(
            "La IA analiza tu voz, identifica errores de pronunciación, pausas y ritmo. "
            "**Te da feedback para mejorar, sin corregir el texto.**"
        )

        if st.session_state.get("neuro_focus_mode", False):
            st.markdown("#### Checklist rápido de lectura")
            st.checkbox("Leí la consigna completa", key="tdah_read_consigna")
            st.checkbox("Practiqué la lectura en voz alta antes de grabar/subir", key="tdah_read_practica")
            st.checkbox("Revisé cómo me sentí al leer (ritmo y respiración)", key="tdah_read_ritmo")
            st.markdown("---")

        st.markdown(f"**Texto para Lectura:** *{TEXTO_LECTURA_AI}*")

        if st.session_state.get("neuro_focus_mode", False):
            st.markdown("#### Texto en partes cortas")
            partes = [p.strip() for p in TEXTO_LECTURA_AI.split(".") if p.strip()]
            for i, parte in enumerate(partes, start=1):
                st.markdown(f"- **Parte {i}:** {parte}.")

        st.markdown("---")

        input_method = st.radio(
            "Selecciona el método de entrada de voz (Simulación):",
            ("Subir Archivo de Audio (.mp3/.wav)", "Usar Micrófono (Grabación en vivo simulada)"),
            key="audio_method",
            horizontal=True,
        )

        audio_input_ready = False
        audio_input_object = None

        if input_method == "Subir Archivo de Audio (.mp3/.wav)":
            audio_input_object = st.file_uploader(
                "Sube tu archivo de lectura (simulado)", type=["wav", "mp3"], key="audio_up"
            )
            if audio_input_object:
                st.success("Archivo de audio cargado. ¡Listo para el análisis de la IA!")
                audio_input_ready = True

        elif input_method == "Usar Micrófono (Grabación en vivo simulada)":
            st.warning(
                "🎤 **Simulación de Grabación:** Normalmente, aquí se integraría un componente "
                "externo para grabar en vivo. Presiona el botón para simular que has terminado de grabar."
            )

            if st.session_state.get("audio_method_prev", None) != "Usar Micrófono (Grabación en vivo simulada)":
                st.session_state["recorded_audio"] = False

            if st.button("Iniciar/Finalizar Grabación (Simulado)", key="btn_record"):
                st.session_state["recorded_audio"] = True

            if st.session_state.get("recorded_audio", False):
                st.success("✅ Audio grabado (Simulado). ¡Listo para el análisis de la IA!")
                audio_input_object = "Simulated_Recording.wav"
                audio_input_ready = True

        st.session_state["audio_method_prev"] = input_method

        if st.button("Analizar Lectura con IA Gemini", key="btn_analyze_reading", disabled=not audio_input_ready):
            with st.spinner("Analizando la fluidez, ritmo y pronunciación del audio con IA Gemini..."):
                analysis_feedback = get_gemini_reading_analysis(audio_input_object)
            st.success("✅ Análisis Completo. Lee el feedback personalizado:")
            st.markdown(analysis_feedback)

    # --- Refuerzo Matemático ---
    with tab_math:
        current_problem = st.session_state["current_math_problem"]

        st.subheader(f"Refuerzo Matemático: {current_problem['titulo']}")
        st.markdown(f"**Consigna:** **{current_problem['consigna']}**")

        if st.session_state.get("neuro_focus_mode", False):
            st.markdown("#### Pasos sugeridos para resolver")
            st.markdown(
                "1. Leé la consigna con calma.\n"
                "2. Marcá en tu cuaderno la parte de la ecuación que querés dejar sola (x, fracción, paréntesis...).\n"
                "3. Inventá un ejemplo parecido con números más simples y probá qué harías ahí.\n"
                "4. Escribí tu respuesta y, al final, reemplazala en la ecuación para ver si se cumple."
            )
            st.checkbox("Ya entendí qué tengo que hacer en este ejercicio", key="tdah_math_entendido")
            st.markdown("---")

        if st.button("🔄 Nuevo Problema (Aleatorio)", key="btn_new_mate"):
            init_math_problem()
            st.rerun()

        col1, col2 = st.columns(2)
        with col1:
            respuesta_mate = st.text_input("Ingresa solo el resultado:", key="res_mate")

        with col2:
            if st.button("Obtener Pista de la IA (No es la solución)", key="btn_tip_mate"):
                st.session_state["show_math_tip"] = True
                st.session_state["math_feedback_message"] = None

        if st.session_state["show_math_tip"]:
            st.info(f"💡 **Tip de Lumi:** {current_problem['tip']}")

        if respuesta_mate:
            if respuesta_mate == current_problem["resultado_correcto"]:
                st.balloons()
                st.session_state["math_feedback_message"] = (
                    "¡Correcto! ¡Competencia adquirida! Pulsa 'Nuevo Problema' para seguir practicando."
                )
                st.session_state["show_math_tip"] = False
            else:
                error_analysis = get_gemini_math_error_analysis(
                    current_problem["consigna"], respuesta_mate, current_problem["resultado_correcto"]
                )
                st.session_state["math_feedback_message"] = error_analysis
                st.session_state["show_math_tip"] = False

        if st.session_state["math_feedback_message"]:
            if "¡Correcto!" in st.session_state["math_feedback_message"]:
                st.success(st.session_state["math_feedback_message"])
            else:
                st.error(st.session_state["math_feedback_message"])

    # --- Desafío por Competencias ---
    with tab_challenge:
        st.subheader("Desafío 360: Aprendizaje Basado en Proyectos (ABP)")

        explicacion_360 = """
        <div class='challenge-explanation'>
            <p><strong>¿Qué es el Desafío por Competencias (Secundaria 360)?</strong></p>
            <p>Esta actividad simula una tarea de la Nueva Secundaria 360. Te pide diseñar un proyecto real, enfocándote en las <strong>competencias</strong> (pensamiento crítico, colaboración) y la <strong>evaluación continua</strong> (formativa). La IA de Gemini analiza tu propuesta pedagógica y te da feedback estratégico, no te da la solución.</p>
        </div>
        """
        st.markdown(explicacion_360, unsafe_allow_html=True)

        problema_360_consigna = (
            "Problema: En el marco de la Nueva Secundaria 360, se te pide diseñar un plan de aula de 4 semanas "
            "que utilice el Aprendizaje Basado en Proyectos (ABP) para enseñar la 'Ley de Hooke'. "
            "¿Qué competencias desarrollarías y cómo evaluarías el proyecto?"
        )
        st.markdown(f"**Consigna:** {problema_360_consigna}")

        respuesta_usuario = st.text_area(
            "Tu propuesta (competencias, proyecto, evaluación continua...):", height=200, key="resp_360"
        )

        if st.button("Enviar Propuesta y Obtener Feedback (IA Gemini)", key="btn_challenge"):
            if len(respuesta_usuario) < 50:
                st.error("❌ Por favor, desarrolla tu respuesta un poco más para obtener un feedback de valor.")
            else:
                with st.spinner("Analizando propuesta con IA Gemini..."):
                    time.sleep(2)
                    gemini_feedback = get_gemini_challenge_feedback(respuesta_usuario)
                st.success("✅ Propuesta recibida. La IA Gemini ha analizado tu respuesta:")
                st.markdown(gemini_feedback)

    # --- Progreso ---
    with tab_progress:
        st.subheader("Mi Evolución y Reconocimientos (Gamificación)")
        col_m1, col_m2 = st.columns(2)
        with col_m1:
            st.metric(
                "Fluidez Lectora (Análisis IA)",
                value=f"{ESTUDIANTE_DATA['progreso_lectura']}%",
                delta="+5% esta semana",
            )
        with col_m2:
            st.metric(
                "Errores Matemáticos (Media)",
                value=f"{ESTUDIANTE_DATA['errores_matematicos']}",
                delta="-2 esta semana",
                delta_color="inverse",
            )

        st.markdown(f"**Insignias Ganadas:** {', '.join(ESTUDIANTE_DATA['insignias'])}")

    # --- Materiales compartidos por el docente ---
    with tab_materiales:
        st.subheader("📂 Materiales que compartió tu docente")

        materiales = st.session_state.get("materiales_aula", [])
        if not materiales:
            st.info("Todavía no hay materiales cargados por el docente en esta demo.")
        else:
            st.caption("Hacé clic en el botón de descargar para guardar el archivo en tu dispositivo.")
            for i, mat in enumerate(materiales, start=1):
                st.markdown(f"**{i}. {mat['nombre']}**  _(subido por el docente)_")
                st.download_button(
                    label="⬇️ Descargar",
                    data=mat["datos"],
                    file_name=mat["nombre"],
                    mime=mat.get("tipo", "application/octet-stream"),
                    key=f"download_material_{i}",
                )
                st.markdown("---")

def teacher_view():
    st.markdown("<h2>👩‍🏫 Panel de Gestión Docente</h2>", unsafe_allow_html=True)
    st.caption("Seguimiento de Trayectorias, carga de registros y Copiloto IA para la enseñanza adaptada.")

    tab1, tab2, tab3, tab4 = st.tabs(
        ["📊 Reportes Automáticos", "🗓️ Gestión de Aula", "💬 Copiloto IA", "💡 Diseño Curricular 360"]
    )

    # --- Reportes Automáticos ---
    with tab1:
        st.subheader("Seguimiento de Trayectorias y Acompañamiento")
        st.info("Reportes automáticos de desempeño, detección de estudiantes en riesgo y acreditación de saberes.")

        reporte_data = {
            "Estudiante": ALUMNOS_CURSO[:4],
            "Fluidez Lectora (%)": [ESTUDIANTE_DATA["progreso_lectura"], 92, 65, 88],
            "Tasa de Error Matemático (Media)": [5, 2, 8, 3],
            "Requiere Acompañamiento": ["Sí (Matemática)", "No", "Sí (Lectura)", "No"],
        }

        df = pd.DataFrame(reporte_data)
        st.dataframe(
            df.style.highlight_max(
                axis=0,
                subset=["Tasa de Error Matemático (Media)"],
                color="#FFCDD2",
            ),
            use_container_width=True,
        )

    # --- Gestión de Aula ---
    with tab2:
        st.subheader("Gestión de Aula: Notas, Asistencia y Tareas")
        st.info("Herramientas simples para registrar notas por competencias, asistencia y tareas de manera unificada.")

        if "registros_docentes" not in st.session_state:
            st.session_state["registros_docentes"] = []

        st.date_input("🗓️ Fecha del registro:", key="date_input")

        col_c1, col_c2 = st.columns(2)
        with col_c1:
            st.selectbox("Materia:", ["Matemática", "Lengua y Literatura", "Física", "Historia"], key="materia_sel")
        with col_c2:
            st.selectbox("Curso:", ["3° Año 'A'", "4° Año 'A'"], key="curso_sel")

        tipo = st.radio(
            "Tipo de Registro:",
            ["Notas (Competencias)", "Asistencia", "Tareas"],
            key="registro_tipo",
            horizontal=True,
        )

        # Notas por alumno
        if tipo == "Notas (Competencias)":
            st.markdown("### 🧮 Carga de notas por competencias")

            alumno_nota = st.selectbox(
                "Alumno a registrar:",
                ALUMNOS_CURSO,
                key="alumno_reg_nota",
            )

            nota_comp = st.selectbox(
                "Nota Competencia 'Resolución de Problemas':",
                options=list(range(1, 11)),
                index=6,  # deja preseleccionado el 7 como antes
                key="nota_comp",
            )
            obs = st.text_area(
                "Observaciones del proceso (Evaluación Formativa):",
                key="obs_area",
                height=100,
            )

            if st.button("Guardar Registro de Nota (Simulado)", key="save_nota"):
                registro = {
                    "tipo": "Nota",
                    "alumno": alumno_nota,
                    "materia": st.session_state["materia_sel"],
                    "curso": st.session_state["curso_sel"],
                    "nota": nota_comp,
                    "observaciones": obs,
                }
                st.session_state["registros_docentes"].append(registro)
                st.success("✅ Registro de nota guardado (simulado).")

        # Asistencia en tabla (toda la lista)
        elif tipo == "Asistencia":
            st.markdown("### 📋 Registro de asistencia del curso")
            st.markdown(
                "**Completa la asistencia marcando el estado por alumno y agrega una observación si es necesario.**"
            )

            header_cols = st.columns([2, 4, 3])
            with header_cols[0]:
                st.markdown("**Alumno**")
            with header_cols[1]:
                st.markdown("**Estado (P / A / T / J)**")
            with header_cols[2]:
                st.markdown("**Observaciones**")

            estados_posibles = ["Presente", "Ausente", "Tardanza", "Justificado"]

            for alumno in ALUMNOS_CURSO:
                slug = alumno.replace(" ", "_").replace("°", "").replace("'", "")

                c1, c2, c3 = st.columns([2, 4, 3])
                with c1:
                    st.markdown(f"**{alumno}**")
                with c2:
                    st.radio(
                        label="Estado",
                        options=estados_posibles,
                        key=f"asis_estado_{slug}",
                        horizontal=True,
                        label_visibility="collapsed",
                    )
                with c3:
                    st.text_input(
                        "Observaciones",
                        key=f"asis_obs_{slug}",
                        label_visibility="collapsed",
                    )

            if st.button("Guardar asistencia del curso (Simulado)", key="save_asistencia_tabla"):
                for alumno in ALUMNOS_CURSO:
                    slug = alumno.replace(" ", "_").replace("°", "").replace("'", "")
                    estado = st.session_state.get(f"asis_estado_{slug}", "Presente")
                    obs = st.session_state.get(f"asis_obs_{slug}", "")

                    registro = {
                        "tipo": "Asistencia",
                        "alumno": alumno,
                        "materia": st.session_state["materia_sel"],
                        "curso": st.session_state["curso_sel"],
                        "estado": estado,
                        "observaciones": obs,
                    }
                    st.session_state["registros_docentes"].append(registro)

                st.success("✅ Asistencia del curso guardada (simulado).")

        # Tareas por alumno
        elif tipo == "Tareas":
            st.markdown("### 📚 Registro de tareas")

            alumno_tarea = st.selectbox(
                "Alumno a registrar:",
                ALUMNOS_CURSO,
                key="alumno_reg_tarea",
            )

            tipo_tarea = st.selectbox(
                "Tipo de tarea:",
                ["Trabajo Práctico", "Guía de ejercicios", "Proyecto ABP", "Otra"],
                key="tipo_tarea",
            )
            entregada = st.checkbox("Tarea entregada", value=True, key="tarea_entregada")
            en_tiempo = st.checkbox("Entregada en tiempo y forma", value=True, key="tarea_tiempo")
            feedback_tarea = st.text_area(
                "Retroalimentación breve (opcional):",
                key="feedback_tarea",
                height=80,
            )

            if st.button("Guardar Registro de Tarea (Simulado)", key="save_tarea"):
                registro = {
                    "tipo": "Tarea",
                    "alumno": alumno_tarea,
                    "materia": st.session_state["materia_sel"],
                    "curso": st.session_state["curso_sel"],
                    "tipo_tarea": tipo_tarea,
                    "entregada": entregada,
                    "en_tiempo": en_tiempo,
                    "feedback": feedback_tarea,
                }
                st.session_state["registros_docentes"].append(registro)
                st.success("✅ Registro de tarea guardado (simulado).")

        # Registros recientes
        if st.session_state["registros_docentes"]:
            st.markdown("---")
            st.markdown("### 📎 Registros recientes (simulados)")
            df_reg = pd.DataFrame(st.session_state["registros_docentes"])
            st.dataframe(df_reg.tail(5), use_container_width=True)

        # --- Materiales para el aula: subida de archivos ---
        st.markdown("---")
        st.subheader("📂 Materiales para el aula (archivos que verá el estudiante)")

        uploaded_files = st.file_uploader(
            "Subí materiales (PDF, presentaciones, imágenes, etc.)",
            type=None,                   # aceptamos cualquier tipo
            accept_multiple_files=True,
            key="file_uploader_materiales",
        )

        if uploaded_files:
            nuevos = 0
            for f in uploaded_files:
                data = f.read()
                st.session_state["materiales_aula"].append(
                    {"nombre": f.name, "tipo": f.type, "datos": data}
                )
                nuevos += 1
            if nuevos:
                st.success(f"✅ Se guardaron {nuevos} archivo(s) para que los estudiantes los vean (simulado).")

        materiales = st.session_state["materiales_aula"]
        if materiales:
            st.markdown("#### Materiales cargados en esta sesión")
            for mat in materiales:
                st.markdown(f"- {mat['nombre']}  _(tipo: {mat['tipo'] or 'desconocido'})_")

        # --- Guía asistida con IA (chatbot) para uso de Lumi ---
        st.markdown("---")
        st.subheader("🤖 Guía asistida con IA para usar Lumi")
        st.caption(
            "Escribe en lenguaje cotidiano qué necesitás hacer. "
            "Ejemplo: *'¿Cómo subo notas de mi curso?'* o *'¿Cómo registro la asistencia?*"
        )

        guia_pregunta = st.chat_input(
            "Pregúntale a Lumi sobre cómo usar el panel de Gestión de Aula:",
            key="chat_input_guide",
        )

        if guia_pregunta:
            with st.chat_message("user"):
                st.write(guia_pregunta)

            with st.chat_message("assistant"):
                respuesta_guia = get_lumi_guide_response(guia_pregunta)
                st.write(respuesta_guia)

    # --- Copiloto IA ---
    with tab3:
        st.subheader("Asistente de IA para Estrategias Didácticas (Copiloto)")
        st.caption(
            "Orienta y apoya el diseño de secuencias, evaluación formativa y reflexión pedagógica. "
            "Pregúntale sobre la Secundaria 360."
        )

        user_input = st.chat_input(
            "Pregúntale al Copiloto (ej. 'Secuencia didactica para ABP' o 'estrategias inclusivas'):",
            key="chat_input_teacher",
        )

        if user_input:
            with st.chat_message("user"):
                st.write(user_input)

            with st.chat_message("assistant"):
                copilot_response = get_gemini_copilot_response(user_input)
                st.write(copilot_response)

        # -------------------------------------------
        # Detector orientativo de texto generado por IA
        # -------------------------------------------
        st.markdown("---")
        st.subheader("🔎 Detector de texto generado por IA (orientativo)")
        st.caption(
            "Pega aquí la respuesta de un estudiante. Lumi te dará una ESTIMACIÓN "
            "de si parece escrita por una IA o por una persona. "
            "No es una prueba definitiva, solo una ayuda para decidir."
        )

        texto_alumno = st.text_area(
            "Texto del alumno / actividad:",
            key="ia_detector_text",
            height=200,
        )

        if st.button("Analizar texto (IA)", key="btn_detector_ia"):
            if len(texto_alumno.strip()) < 30:
                st.error(
                    "Por favor pega un texto un poco más largo "
                    "(al menos 30 caracteres) para poder analizarlo."
                )
            else:
                with st.spinner("Analizando estilo y patrones del texto..."):
                    resultado_detector = get_gemini_ai_text_detector(texto_alumno)

                st.success("✅ Análisis completado (estimación orientativa):")
                st.markdown(resultado_detector)

    # --- Diseño Curricular 360 ---
    with tab4:
        st.subheader("Diseño de Rúbricas y Desafíos 360")
        st.info(
            "Utiliza el poder de la IA para generar rúbricas de evaluación basadas en competencias, "
            "alineadas con la Secundaria 360."
        )

        tema_proyecto = st.text_input("Tema del Proyecto (ej. Ciclo del agua)", key="tema_rubrica")
        competencias_clave = st.text_area(
            "Competencias a Evaluar (ej. Pensamiento crítico, Colaboración)",
            key="competencias_rubrica",
        )

        if st.button("Generar Borrador de Rúbrica (IA)", key="btn_rubrica"):
            if tema_proyecto and competencias_clave:
                st.success(f"✅ Rúbrica de Evaluación Formativa generada por IA para '{tema_proyecto}':")
                st.markdown(
                    """
                | Competencia | Nivel Inicial | Nivel Avanzado | Evidencia de Aprendizaje |
                |---|---|---|---|
                | **Colaboración** | Participa solo cuando se le pide. | Lidera la discusión y motiva al equipo. | Observación en trabajo grupal. |
                | **Pensamiento Crítico** | Describe los hechos sin analizarlos. | Propone soluciones innovadoras basadas en el análisis de datos. | Producto final del proyecto. |
                """
                )
                st.warning("Recuerda: esta es una base, revísala y adáptala a tu contexto áulico.")
            else:
                st.error("Completa el tema y las competencias para generar la rúbrica.")


def terms_and_privacy_view():
    st.markdown("<h2>⚖️ Términos y Condiciones / Políticas de Privacidad</h2>", unsafe_allow_html=True)
    st.caption("Información legal importante sobre el uso de la plataforma Lumi y tus datos.")

    tab_tc, tab_pp = st.tabs(["Términos y Condiciones (T&C)", "Políticas de Privacidad"])

    with tab_tc:
        st.subheader("Términos y Condiciones de Uso (Ejemplo Hackathon)")
        st.markdown(
            """
        1.  **Aceptación de Términos:** El acceso y uso de **Lumi** (la "Plataforma") está sujeto a los presentes T&C. Al utilizar la Plataforma, el usuario acepta todas las condiciones aquí contenidas.
        2.  **Propósito Educativo:** Lumi es una herramienta de apoyo pedagógico. Las funciones de IA están diseñadas para orientar y ofrecer feedback, no para reemplazar la enseñanza docente.
        3.  **Propiedad Intelectual:** Todo el contenido (código, diseño, IA) es propiedad de los desarrolladores del proyecto Lumi.
        4.  **Descargo de Responsabilidad:** La Plataforma se ofrece "tal cual" y los desarrolladores no garantizan la exactitud de todo el feedback de la IA simulada.
        """
        )

    with tab_pp:
        st.subheader("Políticas de Privacidad (Ejemplo Hackathon)")
        st.markdown(
            """
        1.  **Datos Recolectados:** Lumi recolecta datos de uso (interacciones con la IA, progreso en ejercicios) para mejorar la experiencia de aprendizaje y los algoritmos de retroalimentación.
        2.  **Uso de Datos:** Los datos del estudiante (rendimiento, errores) se utilizan únicamente con fines educativos, de seguimiento de trayectoria y para generar reportes automáticos para el docente, alineado con la **Secundaria 360**.
        3.  **Seguridad:** Implementamos medidas de seguridad estándar para proteger los datos contra el acceso no autorizado.
        4.  **Archivos de Audio:** Los audios subidos para el análisis de fluidez lectora son procesados por la IA para su transcripción y análisis, y no se almacenan permanentemente.
        """
        )


# --------------------------------------------------------------------
# 6. RENDER SEGÚN ROL
# --------------------------------------------------------------------

if st.session_state["user_role"] == "Estudiante":
    student_view()
elif st.session_state["user_role"] == "Docente":
    teacher_view()
elif st.session_state["user_role"] == "Términos y Privacidad":
    terms_and_privacy_view()
else:
    st.subheader("¡Bienvenido al Hackathon Edu Tech Mendoza!")
    st.markdown(
        """
    **Lumi** es tu aliado en la transformación educativa. Una plataforma con IA centrada en las **competencias** de la Nueva Secundaria 360.
    """
    )
# --------------------------------------------------------------------
# --------------------------------------------------------------------
# 7. FOOTER COPYRIGHT FIJO (ADAPTADO A TEMA)
# --------------------------------------------------------------------
theme = st.session_state.get("theme_mode", "Claro")

if theme == "Oscuro":
    footer_bg = "rgba(18, 18, 18, 0.95)"
    footer_border = "rgba(255, 255, 255, 0.16)"
    footer_text = "#EEEEEE"
    footer_dot = "#BBBBBB"
    footer_app_name = "#81C784"   # verde más suave para dark mode
elif theme == "Alto contraste":
    footer_bg = "#000000"
    footer_border = "#FFFFFF"
    footer_text = "#FFFFFF"
    footer_dot = "#FFFF00"        # amarillito para separar apellidos
    footer_app_name = "#FFFF00"   # bien visible en alto contraste
else:  # Claro
    footer_bg = "rgba(250, 250, 250, 0.9)"
    footer_border = "rgba(0, 0, 0, 0.08)"
    footer_text = "#666666"
    footer_dot = "#AAAAAA"
    footer_app_name = "#4CAF50"

st.markdown(
    f"""
    <style>
    .lumi-footer {{
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        padding: 0.35rem 0.75rem;
        background: {footer_bg};
        border-top: 1px solid {footer_border};
        text-align: center;
        font-size: 0.8rem;
        color: {footer_text};
        backdrop-filter: blur(6px);
        z-index: 9999;
    }}
    .lumi-footer span.app-name {{
        font-weight: 700;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        color: {footer_app_name};
        margin-right: 0.35rem;
    }}
    .lumi-footer span.dot {{
        margin: 0 0.25rem;
        color: {footer_dot};
    }}
    .lumi-footer span.names {{
        font-style: italic;
    }}
    </style>

    <div class="lumi-footer">
        <span class="app-name">LUMI</span>
        &copy;
        <span class="names">
            Ledesma<span class="dot">·</span>
            Espinosa<span class="dot">·</span>
            Puebla<span class="dot">·</span>
            Romano
        </span>
    </div>
    """,
    unsafe_allow_html=True,
)
