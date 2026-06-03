import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="IA aplicada a la educación",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }
    .title-box {
        background: linear-gradient(135deg, #1f4e79 0%, #2f75b5 100%);
        padding: 1.6rem 1.8rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 1.5rem;
    }
    .title-box h1 {
        margin: 0;
        font-size: 2.2rem;
        letter-spacing: 0.02em;
    }
    .title-box p {
        margin: 0.45rem 0 0 0;
        font-size: 1.1rem;
    }
    .card {
        border: 1px solid #e6e9ef;
        border-radius: 14px;
        padding: 1.1rem 1.2rem;
        background-color: #ffffff;
        box-shadow: 0 1px 5px rgba(0,0,0,0.05);
        margin-bottom: 1rem;
    }
    .section-label {
        font-size: 0.85rem;
        text-transform: uppercase;
        color: #5b677a;
        letter-spacing: 0.08em;
        margin-bottom: 0.2rem;
    }
    .metric-card {
        border: 1px solid #dbe4f0;
        border-left: 6px solid #2f75b5;
        border-radius: 12px;
        padding: 1rem;
        background-color: #fbfdff;
        min-height: 110px;
    }
    .small-muted {
        color: #5f6b7a;
        font-size: 0.94rem;
    }
    div[data-testid="stSidebar"] h1, div[data-testid="stSidebar"] h2, div[data-testid="stSidebar"] h3 {
        color: #1f4e79;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------------
# Datos base para tablas
# -------------------------

fases_output = [
    "Definir el objetivo de la investigación de mercado.",
    "Determinar la población objetivo, considerando criterios geográficos, demográficos, psicográficos y conductuales.",
    "Operacionalizar la variable de interés.",
    "Calcular el tamaño de la muestra mediante muestreo probabilístico.",
    "Diseñar el instrumento de recolección de información, es decir, la encuesta.",
    "Validar el instrumento mediante prueba piloto y revisión de expertos.",
    "Recopilar la información.",
    "Depurar los datos.",
    "Analizar los datos.",
    "Interpretar los resultados.",
    "Presentar los hallazgos del estudio.",
]

criterio_docente = [
    ["Definir el objetivo de la investigación de mercado", "Ayuda a afinar el objetivo."],
    ["Determinar la población objetivo, considerando criterios geográficos, demográficos, psicográficos y conductuales", "Revisión de variables para cada criterio y la viabilidad de obtención o aplicación de cada uno para la segmentación. Ciertas variables no son viables en el contexto del mercado."],
    ["Operacionalizar la variable de interés", "Ayuda a afinar la variable de interés."],
    ["Calcular el tamaño de la muestra mediante muestreo probabilístico", "Calcula de forma correcta el tamaño de la muestra."],
    ["Diseñar el instrumento de recolección de información, es decir, la encuesta", "Revisión de la estructura del cuestionario este debe ser ordenado, breve las preguntas deben ser claras, neutrales, pertinentes y medibles. En algunas preguntas fue necesario ajustar para cumplir con estos criterios."],
    ["Validar el instrumento mediante prueba piloto y revisión de expertos", "Recomienda herramientas para validar el instrumento."],
    ["Recopilar la información", "Da sugerencias para la recopilación de los datos."],
    ["Depurar los datos", "Da sugerencias para la limpieza de los datos."],
    ["Analizar los datos", "Sugiere técnicas de análisis estadístico de acuerdo con el sílabo."],
    ["Interpretar los resultados", "Genera orientaciones para la interpretación de los resultados obtenidos."],
    ["Presentar los hallazgos del estudio", "Da una estructura sugerida para presentar el informe final."],
]

analisis_valor = {
    "La IA sumo valor": [
        "1. Definir el objetivo de la investigación de mercado: Ayudó a afinar el objetivo.",
        "3. Operacionalizar la variable de interés: Ayudó a afinar la variable de interés.",
        "4. Calcular el tamaño de la muestra mediante muestreo probabilístico: Calculó de forma correcta el tamaño de la muestra.",
    ],
    "Resultado Neutro": [
        "2. Determinar la población objetivo, considerando criterios geográficos, demográficos, psicográficos y conductuales: Revisión de variables para cada criterio y la viabilidad de obtención o aplicación de cada uno para la segmentación. Ciertas variables no son viables en el contexto del mercado.",
        "5. Diseñar el instrumento de recolección de información, es decir, la encuesta: Revisión de la estructura del cuestionario este debe ser ordenado, breve las preguntas deben ser claras, neutrales, pertinentes y medibles. En algunas preguntas fue necesario ajustar para cumplir con estos criterios.",
    ],
    "La IA no sumo": [
        "6. Validar el instrumento mediante prueba piloto y revisión de expertos: Recomienda herramientas para validar el instrumento.",
        "7. Recopilar la información: Da sugerencias para la recopilación de los datos.",
        "8. Depurar los datos: Da sugerencias para la limpieza de los datos.",
        "9. Analizar los datos: Sugiere técnicas de análisis estadístico de acuerdo con el sílabo.",
        "10. Interpretar los resultados: Genera orientaciones para la interpretación de los resultados obtenidos.",
        "11. Presentar los hallazgos del estudio: Da una estructura sugerida para presentar el informe final.",
    ],
}

poblacion_objetivo = pd.DataFrame(
    [
        ["Geográfico", "Mujeres residentes en las zonas urbanas de las tres principales ciudades de Ecuador: Cuenca, Quito y Guayaquil."],
        ["Demográfico", "Mujeres con edades comprendidas entre los 18 y 65 años, que cuenten con un ingreso mensual estimado superior a USD 300 (capacidad económica mínima de compra)."],
        ["Psicográfico", "Mujeres con un estilo de vida activo y multifacético, que valoran la versatilidad, el diseño, la comodidad y la moda en su calzado para diferentes roles diarios (trabajo, eventos sociales, actividades diarias y deportivas)."],
        ["Conductual", "Consumidoras habituales de calzado que realizan compras de este producto al menos 1 o 2 veces al año y que demuestran disposición a probar nuevas marcas locales o propuestas de valor adaptadas a su realidad."],
    ],
    columns=["Criterio", "Detalle de Segmentación"],
)

operacionalizacion = pd.DataFrame(
    [
        [
            "Interés de Compra",
            "Cualitativa Nominal Dicotómica",
            "Porcentaje o Proporción (p) de respuestas afirmativas.",
            "¿Le interesaría comprar una nueva línea de calzado femenino formal, casual o deportivo?",
            "Sí (1) / No (0)",
        ]
    ],
    columns=["Variable", "Tipo de Variable", "Indicador", "Pregunta Base", "Opciones de Respuesta"],
)

muestra_ciudades = pd.DataFrame(
    [
        ["Quito", "663.624", "42%", "384 × 0,42 = 161"],
        ["Guayaquil", "695.225", "44%", "384 × 0,44 = 169"],
        ["Cuenca", "221.208", "14%", "384 × 0,14 = 54"],
        ["Total", "1.580.057", "100%", "384 encuestas"],
    ],
    columns=["Ciudad (Estrato)", "Población Femenina Estimada (Ni)", "Peso Relativo (Wi)", "Distribución de la Muestra (ni=n×Wi)"],
)

encuesta = {
    "Sección A: Preguntas de Filtro y Sociodemográficas": [
        {
            "pregunta": "1. ¿Reside usted actualmente en la zona urbana de Cuenca, Quito o Guayaquil? (Filtro Geográfico)",
            "opciones": ["Sí", "No (Terminar encuesta)"],
        },
        {
            "pregunta": "2. ¿Cuál es su rango de edad? (Filtro Demográfico)",
            "opciones": ["Menor de 18 años (Terminar)", "Entre 18 y 35 años", "Entre 36 y 50 años", "Entre 51 y 65 años", "Más de 65 años (Terminar)"],
        },
        {
            "pregunta": "3. ¿Su ingreso mensual estimado individual (o asignado para sus gastos) es superior a USD 300? (Filtro Económico)",
            "opciones": ["Sí", "No (Terminar)"],
        },
        {
            "pregunta": "4. ¿En qué ciudad reside?",
            "opciones": ["Cuenca", "Quito", "Guayaquil"],
        },
    ],
    "Sección B: Comportamiento de Compra y Preferencias": [
        {
            "pregunta": "5. ¿Con qué frecuencia compra calzado para usted al año? (Filtro Conductual)",
            "opciones": ["Menos de 1 vez al año (Terminar)", "1 a 2 veces al año", "3 a 5 veces al año", "Más de 5 veces al año"],
        },
        {
            "pregunta": "6. ¿Qué tipo de calzado utiliza con mayor frecuencia en su día a día? (Opción múltiple, máximo 2 respuestas)",
            "opciones": ["Formal / Ejecutivo", "Casual / Urbano", "Deportivo / Fitness", "Otro (Especifique): ______________"],
        },
        {
            "pregunta": "7. ¿Cuáles son los 3 factores que más influyen al elegir un calzado? (Seleccione máximo 3 opciones)",
            "opciones": ["Precio", "Comodidad / Ergonomía", "Diseño / Tendencia de Moda", "Durabilidad / Calidad de Materiales", "Marca / Prestigio"],
        },
    ],
    "Sección C: Evaluación de Atributos (Escala de Likert)": [
        {
            "pregunta": "8. Valore la importancia que tienen para usted las siguientes características al comprar calzado formal, casual o deportivo: (1: Nada importante | 5: Muy importante)",
            "opciones": [
                "Versatilidad (que el mismo calzado combine con varios estilos): [1] [2] [3] [4] [5]",
                "Apoyo a la producción nacional (MIPYMES ecuatorianas): [1] [2] [3] [4] [5]",
                "Materiales transpirables y suaves: [1] [2] [3] [4] [5]",
            ],
        },
    ],
    "Sección D: Interés en la Nueva Línea y Disposición de Compra": [
        {
            "pregunta": "9. Si una nueva MIPYME local lanzara una línea de calzado femenino que unifique diseños Formales, Casuales y Deportivos bajo altos estándares de comodidad y ergonomía, ¿Le interesaría comprar esta nueva línea? (VARIABLE OBJETIVO)",
            "opciones": ["Sí", "No"],
        },
        {
            "pregunta": "10. ¿Qué modelo de esta nueva línea llamaría más su atención de primera mano? (Cerrada única)",
            "opciones": ["Calzado Formal (Tacos cómodos, mocasines elegantes)", "Calzado Casual (Snakers urbanos, flats)", "Calzado Deportivo (Zapatillas de entrenamiento, caminata)"],
        },
        {
            "pregunta": "11. ¿Cuánto estaría dispuesta a pagar por un par de zapatos de esta nueva línea con altos atributos de comodidad? (Disposición de pago)",
            "opciones": ["De USD 30 a USD 45", "De USD 46 a USD 60", "De USD 61 a USD 75", "Más de USD 75"],
        },
        {
            "pregunta": "12. ¿Qué canales preferiría utilizar para adquirir este calzado? (Opción múltiple)",
            "opciones": ["Tienda física propia de la marca", "Tienda en línea (Sitio web / Redes sociales)", "Grandes cadenas / Tiendas departamentales"],
        },
        {
            "pregunta": "13. ¿Qué atributos adicionales le gustaría encontrar en una nueva marca de calzado? (Pregunta abierta de innovación)",
            "opciones": ["Descripción: __________________________________________________________________"],
        },
    ],
}

# -------------------------
# Funciones de presentación
# -------------------------

def header():
    st.markdown(
        """
        <div class="title-box">
            <h1>IA APLICADA A LA EDUCACIÓN</h1>
            <p><strong>Nombre:</strong> Javier Álvarez</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def card(title: str, text: str):
    st.markdown(
        f"""
        <div class="card">
            <div class="section-label">{title}</div>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_bullets(items):
    for item in items:
        st.markdown(f"- {item}")


def show_encuesta():
    st.subheader("6. Propuesta de Encuesta Estructurada (Máximo 15 Preguntas)")
    st.markdown("**Estudio de Mercado: Nueva Línea de Calzado Femenino**")
    st.markdown(
        "**Introducción:** Estimada participante, el presente cuestionario es estrictamente académico y confidencial. Su objetivo es conocer sus preferencias respecto al calzado femenino."
    )
    for section, questions in encuesta.items():
        with st.expander(section, expanded=False):
            for q in questions:
                st.markdown(f"**{q['pregunta']}**")
                for op in q["opciones"]:
                    st.markdown(f"- [ ] {op}")
                st.markdown("")


# -------------------------
# Navegación
# -------------------------

st.sidebar.title("Contenido")
section = st.sidebar.radio(
    "Seleccione una sección",
    [
        "IA APLICADA A LA EDUCACIÓN",
        "1. Problema docente",
        "2. Datos",
        "3. Herramienta IA",
        "4. Output",
        "5. Criterio Docente",
        "Análisis de Valor",
        "Producto final",
    ],
)

header()

if section == "IA APLICADA A LA EDUCACIÓN":
    st.header("Desarrollo")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="metric-card"><strong>Curso</strong><br><span class="small-muted">Métodos Cuantitativos Aplicados a la MIPYME</span></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="metric-card"><strong>Actividad</strong><br><span class="small-muted">Realización de un estudio de mercado aplicado</span></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="metric-card"><strong>Caso</strong><br><span class="small-muted">Nueva línea de calzado femenino formal, casual y deportivo</span></div>', unsafe_allow_html=True)

elif section == "1. Problema docente":
    st.header("1. Problema docente")
    st.markdown(
        """
        En el curso Métodos Cuantitativos Aplicados a la MIPYME, los/as estudiantes deben elaborar un estudio de mercado como tarea aplicada. Sin embargo, suelen presentar dificultades para formular adecuadamente el objetivo de investigación de mercado, construir variables, diseñar el cuestionario, procesar los datos e interpretar los resultados para una MIPYME.
        """
    )

elif section == "2. Datos":
    st.header("2. Datos")
    st.markdown("- Bibliografía obligatoria")
    st.markdown("- Bibliografía recomendada")

elif section == "3. Herramienta IA":
    st.header("3. Herramienta IA")
    st.markdown("- Gemini: Gem")
    st.markdown("- NotebookLM")
    st.markdown("- Colab")

elif section == "4. Output":
    st.header("4. Output")
    st.markdown(
        "Flujo completo de guía de trabajo para estudiantes sobre la realización de un estudio de mercado aplicado a una MIPYME/emprendimiento."
    )
    st.markdown(
        "La actividad guía a los/as estudiantes paso a paso en el desarrollo completo del estudio de mercado, considerando las siguientes fases:"
    )
    output_df = pd.DataFrame({"Fase": range(1, len(fases_output) + 1), "Descripción": fases_output})
    st.dataframe(output_df, use_container_width=True, hide_index=True)

elif section == "5. Criterio Docente":
    st.header("5. Criterio Docente")
    criterio_df = pd.DataFrame(criterio_docente, columns=["Fase", "Criterio docente"])
    st.dataframe(criterio_df, use_container_width=True, hide_index=True)

elif section == "Análisis de Valor":
    st.header("Análisis de Valor")
    for categoria, items in analisis_valor.items():
        with st.expander(categoria, expanded=True):
            show_bullets(items)

elif section == "Producto final":
    st.header("Producto final")
    st.subheader("Guía de Actividad de Aprendizaje: Desarrollo de un Estudio de Mercado Aplicado a una MIPYME")

    tabs = st.tabs(
        [
            "1. Objetivo",
            "2. Población",
            "3. Variable",
            "4. Muestra",
            "5. Diseño muestral",
            "6. Encuesta",
            "7. Validación",
            "8. Depuración",
            "9. Análisis",
            "10. Interpretación",
            "11. Informe final",
        ]
    )

    with tabs[0]:
        st.subheader("1. Objetivo General del Estudio de Mercado")
        st.markdown(
            "Determinar la viabilidad comercial y estimar la proporción de mujeres residentes en las zonas urbanas de Cuenca, Quito y Guayaquil que manifiestan interés en la introducción de una nueva línea de calzado femenino (formal, casual y deportivo), con el fin de proporcionar insights estratégicos para el posicionamiento y la toma de decisiones comerciales de la MIPYME."
        )

    with tabs[1]:
        st.subheader("2. Delimitación de la Población Objetivo")
        st.markdown(
            "Para garantizar la validez del estudio, la población se ha segmentado utilizando cuatro criterios fundamentales:"
        )
        st.dataframe(poblacion_objetivo, use_container_width=True, hide_index=True)

    with tabs[2]:
        st.subheader("3. Operacionalización de la Variable de Interés")
        st.markdown(
            "La variable principal se operacionaliza conceptual y operacionalmente para asegurar su correcta medición:"
        )
        st.markdown(
            "- **Definición Conceptual:** El \"Interés\" se entiende como la disposición favorable, curiosidad o inclinación de la consumidora hacia la adquisición de la propuesta de valor presentada por la nueva línea de calzado."
        )
        st.markdown(
            "- **Definición Operacional:** Se medirá a través de una variable dicotómica cuantitativa (proporción) mediante una pregunta directa y cerrada de exclusión mutua dentro del instrumento de recolección de información."
        )
        st.dataframe(operacionalizacion, use_container_width=True, hide_index=True)

    with tabs[3]:
        st.subheader("4. Cálculo Detallado del Tamaño de la Muestra")
        st.markdown(
            "Al tratarse de una población finita ($N = 1.580.057$), utilizaremos la fórmula estadística para la estimación de proporciones poblacionales en poblaciones conocidas:"
        )
        st.markdown("**Parámetros de Entrada:**")
        st.markdown("- $N$ (Población Objetivo): 1.580.057")
        st.markdown("- $NC$ (Nivel de Confianza): 95% $\\rightarrow$ lo que equivale a un valor crítico de la distribución normal estándar $Z = 1,96$.")
        st.markdown("- $e$ (Margen de Error): 5% ($0,05$)")
        st.markdown("- $p$ (Proporción Esperada): 50% ($0,50$ como criterio de máxima varianza o variabilidad fenotípica al no poseer estudios previos).")
        st.markdown("- $q$ (Proporción Complementaria): $1 - p = 0,50$")
        st.markdown("**Fórmula:**")
        st.latex(r"n = \frac{Z^2 \cdot P \cdot Q \cdot N}{e^2 \cdot (N - 1) + Z^2 \cdot P \cdot Q}")
        st.markdown("**Sustitución de Valores:**")
        st.latex(r"n = \frac{(1,96)^2 \cdot (0,50) \cdot (0,50) \cdot 1.580.057}{(0,05)^2 \cdot (1.580.057 - 1) + (1,96)^2 \cdot (0,50) \cdot (0,50)}")
        st.latex(r"n = \frac{3,8416 \cdot 0,25 \cdot 1.580.057}{0,0025 \cdot (1.580.056) + 3,8416 \cdot 0,25}")
        st.latex(r"n = \frac{1.517.421,14}{3.950,14 + 0,9604}")
        st.latex(r"n = \frac{1.517.421,14}{3.951,1004}")
        st.markdown("**Resultado:**")
        st.latex(r"n \approx 384,05 \rightarrow \mathbf{384 \text{ encuestas a aplicar.}}")

    with tabs[4]:
        st.subheader("5. Propuesta de Diseño Muestral")
        st.markdown(
            "Para distribuir las 384 encuestas de manera científica y representativa, se propone un muestreo probabilístico estratificado con asignación proporcional. Esto garantiza que el peso muestral de cada ciudad refleje su importancia real en el universo poblacional."
        )
        st.markdown(
            "**Nota didáctica:** Para efectos del ejercicio pedagógico, se asumen los siguientes pesos poblacionales hipotéticos basados en proyecciones demográficas habituales de las tres ciudades:"
        )
        st.dataframe(muestra_ciudades, use_container_width=True, hide_index=True)
        st.markdown(
            "**Método de selección final:** Una vez determinado el número de encuestas por ciudad, la selección de las manzanas, hogares y encuestadas finales se realizará de forma aleatoria sistemática (por ejemplo, mediante rutas aleatorias en zonas comerciales o muestreo aleatorio digital estratificado si se usan bases georreferenciadas)."
        )

    with tabs[5]:
        show_encuesta()

    with tabs[6]:
        st.subheader("7. Validación del Instrumento")
        st.markdown(
            "Antes del despliegue masivo de la encuesta, los estudiantes deben ejecutar dos pasos metodológicos obligatorios:"
        )
        st.markdown(
            "**1. Revisión de Expertos (Validez de Contenido):** Someter el borrador del instrumento a la evaluación de al menos tres profesionales (un experto en marketing/investigación de mercados, un metodólogo/estadístico y un profesional del sector calzado). Ellos evaluarán la claridad, la coherencia teórica y la relevancia de las preguntas mediante una matriz de validación (Aceptada / Modificar / Eliminar)."
        )
        st.markdown(
            "**2. Prueba Piloto:** Aplicar el cuestionario a una pequeña muestra de la población objetivo (entre el 5% y 10% del tamaño muestral; es decir, entre 20 y 30 mujeres)."
        )
        st.markdown(
            "- **Finalidad Práctica:** Identificar preguntas ambiguas, calcular el tiempo promedio de respuesta (fatiga del encuestado) y verificar si las opciones de respuesta cubren la realidad."
        )
        st.markdown(
            "- **Cálculo del Alfa de Cronbach:** Con los datos de la escala Likert obtenidos en el piloto, se calcula este coeficiente en SPSS, Stata o R. Un valor $\\alpha \\ge 0,70$ validará la consistencia interna y confiabilidad del instrumento."
        )

    with tabs[7]:
        st.subheader("8. Criterios para Depurar la Base de Datos")
        st.markdown(
            "Una vez finalizado el levantamiento de información, la base de datos cruda debe pasar por un proceso de limpieza (Data Cleaning) bajo los siguientes criterios:"
        )
        st.markdown(
            "- **Consistencia de Filtros:** Eliminar registros de encuestadas que respondieron negativamente a las preguntas filtro (Preguntas 1, 2, 3 y 5) pero cuyos datos continuaron llenándose por error del sistema o del encuestador."
        )
        st.markdown(
            "- **Valores Atípicos (Outliers) y Datos Perdidos:** Detectar encuestas incompletas (con más del 10% de preguntas sin responder). Si la variable principal (Interés) o las variables demográficas clave están vacías, la encuesta debe ser descartada."
        )
        st.markdown(
            "- **Respuestas Patrón (Monotonía):** Identificar y eliminar encuestas donde la participante haya respondido la misma opción en toda la escala Likert de forma mecánica (ej. responder \"5\" a todo en menos de un minuto), lo que denota sesgo de respuesta."
        )

    with tabs[8]:
        st.subheader("9. Técnicas de Análisis Estadístico Sugeridas")
        st.markdown(
            "Los estudiantes deberán procesar los datos limpios aplicando las siguientes herramientas del software estadístico:"
        )
        st.markdown(
            "- **Análisis Descriptivo (Frecuencias y Porcentajes):** Para caracterizar demográficamente la muestra (distribución de edades, ingresos, ciudades) y cuantificar el interés neto."
        )
        st.markdown(
            "- **Estimación por Intervalos de Confianza:** Calcular el intervalo de confianza (IC al 95%) para la proporción poblacional de la variable objetivo INTERÉS. Esto permitirá inferir entre qué porcentajes mínimo y máximo se encuentra el interés real en el universo total de las 1.580.057 mujeres."
        )
        st.markdown(
            "- **Tablas Cruzadas (Tabulaciones Cruzadas):** Cruzar la variable INTERÉS (Sí/No) con variables predictoras clave como Ciudad, Rango de Edad e Ingresos."
        )
        st.markdown(
            "- **Prueba de Hipótesis y Asociación (Chi-Cuadrado de Pearson):** Aplicar la prueba de Chi-cuadrado para determinar si existe una relación estadísticamente significativa entre el interés de compra y las variables sociodemográficas."
        )
        st.markdown("**Hipótesis de ejemplo:**")
        st.markdown("- $H_0$: El interés en la nueva línea de calzado es independiente de la ciudad de residencia de la consumidora.")
        st.markdown("- $H_1$: El interés en la nueva línea de calzado depende significativamente de la ciudad de residencia de la consumidora (si $p\\text{-valor} < 0,05$).")

    with tabs[9]:
        st.subheader("10. Orientaciones para Interpretar los Resultados")
        st.markdown(
            "Para que el análisis tenga valor gerencial para la MIPYME, los estudiantes no deben limitarse a transcribir gráficos, sino que deben ligar los datos con la toma de decisiones:"
        )
        st.markdown(
            "- **De lo Estadístico a lo Estratégico:** Si el estudio arroja un interés del 65% ($p = 0,65$) con un error del 5%, la interpretación debe explicar que en el peor de los escenarios (límite inferior del IC = 60%), la aceptación es mayoritaria."
        )
        st.markdown(
            "- **Segmentación del Target:** Analizar qué grupo etario y qué ciudad concentran el mayor porcentaje del \"Sí\". Por ejemplo, si en Quito el interés es del 80% y en Guayaquil del 45%, se debe orientar la estrategia de distribución física inicial y pauta digital prioritariamente hacia la capital."
        )
        st.markdown(
            "- **Elasticidad de la Propuesta de Valor:** Contrastar los modelos preferidos con la disposición de pago. Si el modelo deportivo es el más votado pero el rango de precio seleccionado mayoritariamente es el más bajo (USD 30-45), se alertará a la dirección comercial de la MIPYME sobre la necesidad de optimizar costos de producción para ser competitivos."
        )

    with tabs[10]:
        st.subheader("11. Estructura Sugerida para Presentar los Hallazgos Finales (Informe Ejecutivo)")
        st.markdown(
            "El entregable final de los estudiantes debe estructurarse bajo un formato de consultoría profesional:"
        )
        st.markdown("1. **Portada y Resumen Ejecutivo:** Síntesis de una página que contenga el objetivo, la muestra final lograda, el hallazgo principal (proporción de interés) y la recomendación clave para el emprendimiento.")
        st.markdown("2. **Introducción y Objetivos:** Justificación del estudio de mercado en el contexto de las MIPYMES de calzado en Ecuador.")
        st.markdown("3. **Metodología Aplicada:** Ficha técnica del estudio (Detalle del diseño muestral, tamaño de muestra final, margen de error real, fechas de levantamiento y software utilizado).")
        st.markdown("4. **Análisis y Resultados:**")
        st.markdown("   - Análisis univariado (Gráficos sectoriales y de barras de la demanda).")
        st.markdown("   - Análisis bivariado (Tablas cruzadas relevantes con sus respectivas pruebas Chi-cuadrado interpretadas).")
        st.markdown("   - Cálculo e interpretación del intervalo de confianza para el interés.")
        st.markdown("5. **Conclusiones de Viabilidad Comercial:** Diagnóstico claro basado en datos sobre si el proyecto es viable, qué nicho es el óptimo y qué atributos son los más valorados.")
        st.markdown("6. **Recomendaciones Estratégicas para la MIPYME:** Propuestas tácticas de Marketing Mix (Estrategia de producto a priorizar, sugerencia de precios de introducción, canales de comercialización recomendados y mensajes clave para campañas publicitarias).")
