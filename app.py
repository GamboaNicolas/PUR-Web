import streamlit as st

st.set_page_config(
    page_title="PUR Rosario | Demo Streamlit",
    page_icon="🌊",
    layout="wide",
)

st.markdown(
    """
    <style>
    :root {
        --pur-yellow: #f2c94c;
        --pur-dark: #101820;
        --pur-blue: #15314b;
        --pur-light: #f7f7f2;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    .hero {
        padding: 4.5rem 2.5rem;
        border-radius: 28px;
        background:
            radial-gradient(circle at top right, rgba(242, 201, 76, 0.35), transparent 32%),
            linear-gradient(135deg, #101820 0%, #15314b 55%, #1c4c6d 100%);
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 18px 45px rgba(16, 24, 32, 0.22);
    }

    .hero h1 {
        font-size: 3.4rem;
        line-height: 1.05;
        margin-bottom: 0.7rem;
        letter-spacing: -0.04em;
    }

    .hero p {
        max-width: 760px;
        font-size: 1.15rem;
        opacity: 0.94;
    }

    .eyebrow {
        color: var(--pur-yellow);
        text-transform: uppercase;
        font-weight: 800;
        letter-spacing: 0.14em;
        font-size: 0.8rem;
        margin-bottom: 0.8rem;
    }

    .section-title {
        font-size: 2rem;
        font-weight: 800;
        letter-spacing: -0.03em;
        margin-top: 0.4rem;
        margin-bottom: 0.5rem;
    }

    .card {
        padding: 1.35rem;
        border-radius: 22px;
        background: white;
        border: 1px solid rgba(16, 24, 32, 0.08);
        box-shadow: 0 10px 28px rgba(16, 24, 32, 0.08);
        min-height: 190px;
    }

    .card h3 {
        margin-top: 0;
        margin-bottom: 0.55rem;
        font-size: 1.25rem;
    }

    .card p {
        color: #3e4c59;
    }

    .pill {
        display: inline-block;
        padding: 0.35rem 0.75rem;
        border-radius: 999px;
        background: rgba(242, 201, 76, 0.22);
        color: #7a5d00;
        font-size: 0.82rem;
        font-weight: 700;
        margin-bottom: 0.8rem;
    }

    .callout {
        padding: 1.4rem 1.6rem;
        border-left: 6px solid var(--pur-yellow);
        border-radius: 18px;
        background: #fff8da;
        color: #27323a;
        margin: 1rem 0 1.5rem 0;
    }

    .footer {
        margin-top: 2rem;
        padding: 1rem 0;
        color: #667085;
        font-size: 0.9rem;
        text-align: center;
    }

    [data-testid="stSidebar"] {
        background: #f7f7f2;
    }

    [data-testid="stSidebar"] h1 {
        font-size: 1.4rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.sidebar.title("🌊 PUR Demo")
st.sidebar.caption("App simple para probar hosting")
page = st.sidebar.radio(
    "Secciones",
    ["Inicio", "Áreas", "Proyecto"],
)

st.sidebar.divider()
st.sidebar.info(
    "Esta es una demo de referencia hecha en Streamlit. "
    "No busca replicar toda la web original."
)

if page == "Inicio":
    st.markdown(
        """
        <section class="hero">
            <div class="eyebrow">Pastoral Universitaria de Rosario</div>
            <h1>Una landing simple para probar Streamlit</h1>
            <p>
                Demo institucional inspirada en PUR: comunidad, universidad,
                servicio y encuentro. La idea es validar el despliegue en el nuevo
                hosting con una app liviana, clara y fácil de modificar.
            </p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Secciones", "3", "Demo mínima")
    with col2:
        st.metric("Tecnología", "Streamlit", "Python")
    with col3:
        st.metric("Objetivo", "Hosting", "Prueba inicial")

    st.markdown('<div class="section-title">¿De qué se trata?</div>', unsafe_allow_html=True)
    st.write(
        "Esta app presenta una versión reducida de una página institucional. "
        "Incluye una portada, tarjetas de áreas y una sección de proyecto para "
        "probar navegación, estilos, layout responsive y despliegue."
    )

    st.markdown(
        """
        <div class="callout">
            <strong>Lema de referencia:</strong> “Naveguemos mar adentro y echemos las redes”.
            En esta demo lo usamos solo como inspiración visual y narrativa.
        </div>
        """,
        unsafe_allow_html=True,
    )

elif page == "Áreas":
    st.markdown('<div class="eyebrow">Equipos</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Áreas de referencia</div>', unsafe_allow_html=True)
    st.write(
        "Estas tarjetas son un ejemplo de cómo mostrar equipos, actividades o líneas "
        "de trabajo dentro de una app institucional."
    )

    areas = [
        {
            "icon": "🎨",
            "title": "Arte y Diseño",
            "tag": "Creatividad",
            "text": "Espacio para comunicar visualmente actividades, campañas, piezas gráficas y propuestas culturales.",
        },
        {
            "icon": "🤝",
            "title": "Sociales",
            "tag": "Comunidad",
            "text": "Grupo orientado al encuentro, el diálogo, la formación humana y la participación universitaria.",
        },
        {
            "icon": "🌱",
            "title": "Ecopuring",
            "tag": "Cuidado común",
            "text": "Área enfocada en conciencia ambiental, hábitos sostenibles y actividades de servicio.",
        },
    ]

    cols = st.columns(3)
    for col, area in zip(cols, areas):
        with col:
            st.markdown(
                f"""
                <div class="card">
                    <div style="font-size:2rem;">{area["icon"]}</div>
                    <span class="pill">{area["tag"]}</span>
                    <h3>{area["title"]}</h3>
                    <p>{area["text"]}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.divider()
    selected = st.selectbox("Elegí un área para ver un mensaje de ejemplo", [a["title"] for a in areas])
    st.success(f"Seleccionaste: {selected}. Esta interacción sirve para validar componentes básicos de Streamlit.")

elif page == "Proyecto":
    st.markdown('<div class="eyebrow">Acción</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Proyecto de referencia</div>', unsafe_allow_html=True)

    left, right = st.columns([1.2, 1])
    with left:
        st.write(
            "Esta sección simula una página de proyecto solidario o actividad especial. "
            "Puede usarse para contar objetivos, fechas, responsables y próximos pasos."
        )
        st.markdown(
            """
            <div class="card">
                <h3>Manos a la obra</h3>
                <p>
                    Ejemplo de bloque para describir una iniciativa concreta:
                    diagnóstico, planificación, jornadas de trabajo y cierre.
                </p>
                <p>
                    La idea es comprobar que el hosting soporte contenido estático,
                    estilos personalizados y componentes interactivos.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with right:
        st.subheader("Próximos pasos")
        st.checkbox("Validar deploy")
        st.checkbox("Probar navegación")
        st.checkbox("Ajustar identidad visual")
        st.checkbox("Agregar imágenes reales")

        st.subheader("Contacto")
        name = st.text_input("Nombre")
        message = st.text_area("Mensaje")
        if st.button("Simular envío"):
            if name.strip() and message.strip():
                st.toast("Mensaje simulado correctamente", icon="✅")
                st.write(f"Gracias, {name}. Este formulario es solo demostrativo.")
            else:
                st.warning("Completá nombre y mensaje para probar la interacción.")

st.markdown(
    """
    <div class="footer">
        Demo Streamlit de referencia · No es una réplica completa del sitio original
    </div>
    """,
    unsafe_allow_html=True,
)
