# app_cvrd.py
import streamlit as st
from contenido_cvrd import (
    INFO_GENERAL,
    PILARES,
    QUIENES_SOMOS,
    REDUCCION_DANOS,
    AREAS_ACCION,
    PERFILES_PARTICIPACION
)

st.set_page_config(
    page_title="CVRD | Coalición Venezolana de Reducción de Daños",
    page_icon="🤝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos CSS institucionales
st.markdown("""
    <style>
    .hero-box {
        background-color: #f0f4f8;
        padding: 2.5rem;
        border-radius: 12px;
        border-left: 6px solid #1b4965;
        margin-bottom: 2rem;
    }
    .hero-title {
        color: #1b4965;
        font-size: 2.4rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    .hero-motto {
        color: #2a9d8f;
        font-size: 1.4rem;
        font-style: italic;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    .status-badge {
        background-color: #fff3cd;
        color: #856404;
        padding: 0.3rem 0.7rem;
        border-radius: 6px;
        font-size: 0.85rem;
        font-weight: 600;
        border: 1px solid #ffeeba;
        display: inline-block;
        margin-bottom: 1rem;
    }
    .pillar-card {
        background-color: #ffffff;
        padding: 1.5rem;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.04);
        height: 100%;
    }
    </style>
""", unsafe_allow_html=True)

# Control de navegación mediante estado de sesión
SECCIONES = [
    "Inicio",
    "Quiénes somos",
    "Reducción de daños",
    "Áreas de acción",
    "Nuestra coalición",
    "Recursos",
    "Noticias y eventos",
    "Participa",
    "Contacto"
]

if "pagina_actual" not in st.session_state:
    st.session_state.pagina_actual = "Inicio"

def cambiar_pagina(destino):
    st.session_state.pagina_actual = destino

# --- MENÚ LATERAL ---
with st.sidebar:
    st.markdown(f"### 🤝 {INFO_GENERAL['siglas']} Venezuela")
    st.caption(INFO_GENERAL["subtitulo_barra"])
    st.markdown("---")
    
    seleccion = st.radio(
        "Navegación",
        SECCIONES,
        index=SECCIONES.index(st.session_state.pagina_actual)
    )
    if seleccion != st.session_state.pagina_actual:
        st.session_state.pagina_actual = seleccion
        st.rerun()
        
    st.markdown("---")
    st.info(INFO_GENERAL["aviso_lateral"])

menu = st.session_state.pagina_actual

# --- 1. INICIO ---
if menu == "Inicio":
    st.markdown(f"""
        <div class="hero-box">
            <div class="status-badge">{INFO_GENERAL['estado_banner']}</div>
            <div class="hero-title">{INFO_GENERAL['titulo']}</div>
            <div class="hero-motto">{INFO_GENERAL['lema']}</div>
            <p style="font-size: 1.1rem; color: #333333; line-height: 1.6;">{INFO_GENERAL['bienvenida_p1']}</p>
            <p style="font-size: 1.05rem; color: #444444; line-height: 1.6;">{INFO_GENERAL['bienvenida_p2']}</p>
        </div>
    """, unsafe_allow_html=True)

    col_btn1, col_btn2, col_btn3 = st.columns(3)
    with col_btn1:
        if st.button("📘 Conoce la reducción de daños", use_container_width=True):
            cambiar_pagina("Reducción de daños")
            st.rerun()
    with col_btn2:
        if st.button("🤝 Únete a la coalición", use_container_width=True):
            cambiar_pagina("Participa")
            st.rerun()
    with col_btn3:
        if st.button("📂 Explora nuestros recursos", use_container_width=True):
            cambiar_pagina("Recursos")
            st.rerun()

    st.markdown("---")
    st.subheader("Nuestros pilares fundamentales")
    
    cols = st.columns(len(PILARES))
    for col, (titulo, desc) in zip(cols, PILARES):
        with col:
            st.markdown(f"""
                <div class="pillar-card">
                    <h4>{titulo}</h4>
                    <p>{desc}</p>
                </div>
            """, unsafe_allow_html=True)

# --- 2. QUIÉNES SOMOS ---
elif menu == "Quiénes somos":
    st.title("Quiénes somos")
    st.markdown('<div class="status-badge">Marco Institucional Propuesto</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🎯 Nuestra misión")
        st.write(QUIENES_SOMOS["mision"])
    with col2:
        st.subheader("🔭 Nuestra visión")
        st.write(QUIENES_SOMOS["vision"])

    st.markdown("---")
    st.subheader("🧭 Nuestros valores")
    v_cols = st.columns(3)
    for idx, (titulo, desc) in enumerate(QUIENES_SOMOS["valores"]):
        with v_cols[idx % 3]:
            st.markdown(f"**• {titulo}:** {desc}")

# --- 3. REDUCCIÓN DE DAÑOS ---
elif menu == "Reducción de daños":
    st.title("¿Qué es la reducción de daños?")
    st.markdown(f"#### *{REDUCCION_DANOS['subtitulo']}*")
    st.write(REDUCCION_DANOS["definicion"])
    
    st.subheader("Principios fundamentales")
    for p in REDUCCION_DANOS["principios"]:
        st.markdown(f"✅ {p}")

    st.markdown("---")
    st.subheader("Preguntas frecuentes (FAQ)")
    for pregunta, respuesta in REDUCCION_DANOS["faqs"].items():
        with st.expander(pregunta):
            st.write(respuesta)

# --- 4. ÁREAS DE ACCIÓN ---
elif menu == "Áreas de acción":
    st.title("Áreas de acción propuestas")
    st.markdown('<div class="status-badge">Líneas estratégicas en diseño</div>', unsafe_allow_html=True)
    st.write("Estas líneas de trabajo definen la hoja de ruta técnica y comunitaria proyectada para la coalición:")

    tab1, tab2, tab3 = st.tabs([
        "A. Prevención de sobredosis",
        "B. Salud mental y consumo",
        "C. Prevención de VIH y hepatitis"
    ])

    with tab1:
        st.subheader("A. Prevención de sobredosis")
        st.write("Promover información científica y educación comunitaria sobre:")
        for item in AREAS_ACCION["sobredosis"]:
            st.markdown(f"* {item}")

    with tab2:
        st.subheader("B. Salud mental y consumo de sustancias")
        st.write("Promover enfoques clínicos y comunitarios humanizados:")
        for item in AREAS_ACCION["salud_mental"]:
            st.markdown(f"* {item}")

    with tab3:
        st.subheader("C. Prevención del VIH y hepatitis virales")
        st.write("Impulsar estrategias de salud preventiva en articulación con redes sanitarias:")
        for item in AREAS_ACCION["vih_hepatitis"]:
            st.markdown(f"* {item}")

# --- 5. NUESTRA COALICIÓN ---
elif menu == "Nuestra coalición":
    st.title("Nuestra coalición")
    st.warning("🚧 **Estado de articulación:** Actualmente nos encontramos en etapa de convocatoria y construcción de red. Aún no existen alianzas institucionales formalizadas.")
    st.subheader("¿Quiénes conformarán la CVRD?")
    st.markdown("""
    Buscamos articular un espacio plural compuesto por:
    * **Personas con experiencia vivida:** El centro y liderazgo de nuestras acciones.
    * **Organizaciones comunitarias y sociedad civil:** Colectivos que trabajan en territorio.
    * **Profesionales de la salud:** Médicos, psicólogos, enfermeros y trabajadores sociales.
    * **Academia e investigación:** Investigadores en salud pública y políticas de drogas.
    * **Defensores de derechos humanos:** Especialistas en marco legal y antidiscriminación.
    """)

# --- 6. RECURSOS ---
elif menu == "Recursos":
    st.title("Centro de recursos")
    st.info("📚 **Biblioteca en construcción:** Próximamente publicaremos guías adaptadas al contexto venezolano, directorios verificados de atención y literatura científica.")
    col_r1, col_r2 = st.columns(2)
    with col_r1:
        st.markdown("### Materiales proyectados")
        st.markdown("- Guía básica de lenguaje no estigmatizante.\n- Cartilla informativa sobre prevención de emergencias.\n- Glosario de salud pública y derechos humanos.")
    with col_r2:
        st.markdown("### Directorios futuros")
        st.markdown("- Centros de atención sanitaria y salud mental.\n- Organizaciones aliadas en pruebas de VIH y hepatitis.\n- Líneas de orientación y apoyo comunitario.")

# --- 7. NOTICIAS Y EVENTOS ---
elif menu == "Noticias y eventos":
    st.title("Noticias y eventos")
    st.write("Espacio destinado a difundir mesas de trabajo, conversatorios, capacitaciones y comunicados de la coalición.")
    st.info("📅 **Próxima actividad:** Convocatoria abierta para el primer encuentro virtual de articulación comunitaria y mesas técnicas.")

# --- 8. PARTICIPA ---
elif menu == "Participa":
    st.title("Participa en la construcción de la CVRD")
    st.write("Si deseas sumar tu experiencia, conocimientos o representar a una organización en esta iniciativa en formación, completa el siguiente registro de interés:")

    with st.form("form_participa"):
        nombre = st.text_input("Nombre completo o seudónimo")
        correo = st.text_input("Correo electrónico de contacto")
        rol = st.selectbox("Perfil de participación", PERFILES_PARTICIPACION)
        estado = st.text_input("Estado / Ciudad en Venezuela (opcional)")
        mensaje = st.text_area("¿Cómo te gustaría colaborar con la coalición?")

        if st.form_submit_button("Enviar expresión de interés"):
            if nombre and correo:
                st.success(f"¡Gracias, {nombre}! Hemos registrado tu interés en participar. Nos pondremos en contacto pronto.")
            else:
                st.error("Por favor, indica al menos un nombre y un correo electrónico.")

# --- 9. CONTACTO ---
elif menu == "Contacto":
    st.title("Contacto")
    st.write("Canales de comunicación institucional para consultas, prensa o propuestas de articulación.")

    col_c1, col_c2 = st.columns(2)
    with col_c1:
        with st.form("form_contacto"):
            remitente = st.text_input("Tu nombre")
            email_remitente = st.text_input("Tu correo electrónico")
            asunto = st.text_input("Asunto")
            cuerpo = st.text_area("Mensaje")
            if st.form_submit_button("Enviar mensaje"):
                if remitente and email_remitente and cuerpo:
                    st.success("Mensaje enviado correctamente. Te responderemos a la brevedad.")
                else:
                    st.error("Por favor completa los campos obligatorios.")
                    with col_c2:
                        st.markdown("### Canales directos")
                        st.markdown("📧 Correo: contacto@cvrd-venezuela.org (ejemplo)")
                        st.markdown("📍 Ámbito: Nacional (Venezuela)")
                        st.markdown("🔒 Confidencialidad: Todas las comunicaciones son tratadas bajo estricta reserva y respeto.")
