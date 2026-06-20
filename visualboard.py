import streamlit as st
import pandas as pd
from datetime import datetime
from PIL import Image
import io
import base64

# =====================================================================
# --- CONFIGURACIÓN DE PÁGINA (ESTILO SPARTAN NOTES) ---
# =====================================================================
st.set_page_config(
    page_title="Spartan Notes",
    page_icon="🛡️",
    layout="centered"
)

# Inicializar la memoria del Journal si no existe
if 'journal_data' not in st.session_state:
    st.session_state.journal_data = []

# =====================================================================
# --- BARRA LATERAL: CONTROL DE IDENTIDAD VISUAL ---
# =====================================================================
st.sidebar.title("🛡️ Spartan Settings")
st.sidebar.write("Personaliza tu entorno de control:")

# Cargador interactivo en la página web para la imagen de fondo
bg_file = st.sidebar.file_uploader(
    "📸 Cambiar imagen de fondo:", 
    type=["png", "jpg", "jpeg"],
    help="Sube cualquier wallpaper para personalizar tu espacio de trabajo sin tocar el código."
)

# Convertir la imagen subida a formato web (Base64) para inyectarla en el CSS
bg_css = ""
if bg_file is not None:
    file_bytes = bg_file.read()
    base64_image = base64.b64encode(file_bytes).decode()
    # Inyectamos el fondo dinámicamente con un overlay oscuro del 85% para mantener legible el texto
    bg_css = f"""
    background: linear-gradient(rgba(25, 25, 25, 0.85), rgba(25, 25, 25, 0.85)), 
                url("data:image/jpeg;base64,{base64_image}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    """
else:
    # Fondo por defecto si el usuario no ha arrastrado ninguna imagen
    bg_css = "background-color: #191919;"

# =====================================================================
# --- ESTILOS CSS AVANZADOS (RESPETA EL ENTORNO NOTION DRK) ---
# =====================================================================
st.markdown(f"""
    <style>
    /* Aplicación del fondo dinámico */
    .stApp {{
        {bg_css}
    }}
    
    /* Configuración de Tipografías */
    h1, h2, h3 {{ 
        color: #ffffff !important; 
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
        font-weight: 700;
        letter-spacing: -0.5px;
    }}
    p, li, label, span {{ color: #cccccc !important; font-size: 15px; }}
    
    /* Bloques Translúcidos tipo Notion con efecto de cristal esmerilado */
    .notion-block {{
        background-color: rgba(32, 32, 32, 0.85);
        padding: 18px;
        border-radius: 6px;
        border: 1px solid rgba(47, 47, 47, 0.7);
        margin-bottom: 12px;
        backdrop-filter: blur(5px);
    }}
    
    /* Botones Estilizados */
    .stButton>button {{ 
        background-color: #202020; 
        color: #ffffff; 
        border: 1px solid #333333;
        border-radius: 4px;
    }}
    .stButton>button:hover {{
        background-color: #2f2f2f;
        border: 1px solid #555555;
    }}
    </style>
    """, unsafe_allow_html=True)

# =====================================================================
# --- INTERFAZ PRINCIPAL DE SPARTAN NOTES ---
# =====================================================================
st.title("🛡️ Spartan Notes")
st.caption("The official minimalist financial ecosystem and strategic trade journal for Spartan Bot.")
st.write("---")

# --- 1. ENGLISH & TRADING MASTERY (GLOSARIO) ---
with st.expander("📖 English & Trading Mastery / Glosario"):
    st.markdown("""
    | English Term | Significado en Español | Practical Context / Contexto Práctico |
    | :--- | :--- | :--- |
    | **Screenshot** | Captura de Pantalla | Visual proof of your trade setups. / *Prueba visual de tus entradas.* |
    | **Risk-to-Reward** | Riesgo-Beneficio | Core math to protect your hard-earned capital. / *Matemática vital.* |
    | **Position Sizing** | Calculation / Cálculo | Mathematical entry optimization. / *Cálculo matemático de entrada.* |
    | **Upload** | Subir / Cargar archivo | Transferring your image file to the workspace. / *Cargar tu imagen.* |
    """)

st.write("---")

# --- 2. CALCULADORA DE GESTIÓN DE RIESGO ---
st.subheader("🧮 Advanced Position Sizing / Gestión de Riesgo")
col_calc1, col_calc2 = st.columns(2)

with col_calc1:
    account_balance = st.number_input("Account Balance ($USD):", min_value=100, value=1000, step=100)
    risk_percentage = st.slider("Risk Percentage (%):", min_value=0.5, max_value=5.0, value=1.0, step=0.5)

with col_calc2:
    stop_loss_pips = st.number_input("Stop Loss Distance (Pips):", min_value=1, value=15, step=1)
    pip_value = st.number_input("Pip Value ($USD per 1 lot):", min_value=1.0, value=10.0, step=0.5)

cash_at_risk = account_balance * (risk_percentage / 100)
lot_size = cash_at_risk / (stop_loss_pips * pip_value) if (stop_loss_pips * pip_value) > 0 else 0

st.markdown(f"""
<div class='notion-block'>
    <span style='color: #ffffff; font-weight: bold;'>📊 Execution Metrics:</span><br>
    • Maximum Cash at Risk: <span style='color:#ff4b4b; font-weight:bold;'>${cash_at_risk:,.2f} USD</span><br>
    • Calculated Lot Size: <span style='color:#00e676; font-weight:bold;'>{lot_size:.2f} Lots</span>
</div>
""", unsafe_allow_html=True)

st.write("---")

# --- 3. BITÁCORA DE OPERACIONES (TRADE JOURNAL) ---
st.subheader("📝 Spartan Journal / Bitácora de Operaciones")

if st.button("🧹 Clear Old Session / Limpiar Sesión Antigua"):
    st.session_state.journal_data = []
    st.rerun()

with st.form("journal_form", clear_on_submit=False):
    col_j1, col_j2 = st.columns(2)
    with col_j1:
        asset_name = st.text_input("Asset / Activo:", value="EURCHF")
        trade_type = st.selectbox("Type / Dirección:", ["BUY / COMPRA", "SELL / VENTA"])
        confluences = st.slider("Confluences Matched (x/9):", min_value=1, max_value=9, value=6)
    with col_j2:
        trade_result = st.selectbox("Outcome / Resultado:", ["WIN / GANADA 🟢", "LOSS / PERDIDA 🔴", "PENDING / PENDIENTE 🟡"])
        pips_gained_lost = st.number_input("Pips Net (+/-):", value=0)

    default_template = (
        "1. Technical Reason (¿Por qué tomé este trade?):\n"
        "- \n\n"
        "2. Strategy & Confluences (Estrategia):\n"
        "- \n\n"
        "3. Mindset (Psicología y Emociones):\n"
        "- "
    )
    
    notes_input = st.text_area(
        "📝 Trade Execution Analysis / Decisiones y Confluencias de la Entrada:",
        value=default_template,
        height=160
    )
    
    uploaded_screenshot = st.file_uploader("📸 Upload Screenshot / Arrastra tu captura aquí:", type=["png", "jpg", "jpeg"])
        
    submit_trade = st.form_submit_button("Log Position / Guardar Bloque ⚡")

if submit_trade:
    img_bytes = None
    if uploaded_screenshot is not None:
        img_bytes = uploaded_screenshot.read()

    new_entry = {
        "Date/Time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Asset": asset_name,
        "Type": trade_type,
        "Confluences": f"{confluences}/9",
        "Pips": pips_gained_lost,
        "Outcome": trade_result,
        "Notes": notes_input,
        "ImageBytes": img_bytes
    }
    st.session_state.journal_data.append(new_entry)
    st.success("Position successfully logged into Spartan Notes! / ¡Bloque guardado!")

# Despliegue de Registros Guardados
st.markdown("### 📋 Logged Blocks / Entradas Registradas")
if st.session_state.journal_data:
    df_entries = []
    for entry in st.session_state.journal_data:
        df_entries.append({
            "Date": entry.get("Date/Time", ""),
            "Asset": entry.get("Asset", ""),
            "Type": entry.get("Type", ""),
            "Confluences": entry.get("Confluences", ""),
            "Pips": entry.get("Pips", 0),
            "Outcome": entry.get("Outcome", ""),
            "Notes": entry.get("Notes", "")
        })
    st.dataframe(pd.DataFrame(df_entries), use_container_width=True)
    
    st.markdown("#### 🔍 Visual Audit / Galería de Análisis")
    for idx, entry in enumerate(reversed(st.session_state.journal_data)):
        with st.container():
            current_asset = entry.get('Asset', 'Unknown')
            current_type = entry.get('Type', 'Unknown')
            current_date = entry.get('Date/Time', '')
            current_outcome = entry.get('Outcome', '')
            current_pips = entry.get('Pips', 0)
            current_conf = entry.get('Confluences', '')
            current_notes = entry.get('Notes', '')
            current_img_bytes = entry.get('ImageBytes', None)

            formatted_notes = current_notes.replace("\n", "<br>")

            st.markdown(f"""
            <div class='notion-block'>
                <b style='color:#ffffff; font-size:16px;'>📌 {current_asset} - {current_type} ({current_date})</b><br>
                <span style='color:#00e676;'>Result: {current_outcome}</span> | <span>Pips: {current_pips}</span> | <span>Confluences: {current_conf}</span><br><br>
                <div style='background-color: rgba(20, 20, 20, 0.6); padding: 12px; border-left: 3px solid #00e676; border-radius: 2px;'>
                    <span style='color: #ffffff; font-weight: bold;'>🧠 Decision-Making & Trade Logic:</span><br><br>
                    <i style='color: #e0e0e0; font-family: monospace;'>{formatted_notes}</i>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if current_img_bytes is not None:
                image = Image.open(io.BytesIO(current_img_bytes))
                st.image(image, caption=f"Analysis Screenshot - {current_asset}", use_container_width=True)
else:
    st.info("No trades logged in this workspace yet. / Vacío.")

st.write("---")

# --- 4. MARCO FINANCIERO MENSUAL ---
st.subheader("📊 Financial Framework / Objetivos")
gasto_casa, gasto_comida, gasto_internet, servicios, entretenimiento, varios_hormiga = 5000, 6000, 700, 900, 338, 4000
expenses_total = gasto_casa + gasto_comida + gasto_internet + servicios + entretenimiento + varios_hormiga

col_f1, col_f2 = st.columns(2)
with col_f1:
    st.write(f"🏠 **Housing:** ${gasto_casa:,} MXN")
    st.write(f"🛒 **Groceries:** ${gasto_comida:,} MXN")
    st.write(f"🌐 **Internet:** ${gasto_internet:,} MXN")
with col_f2:
    st.write(f"⚡ **Utilities:** ${servicios:,} MXN")
    st.write(f"🍿 **Entertainment:** ${entretenimiento:,} MXN")
    st.write(f"🍟 **Miscellaneous:** ${varios_hormiga:,} MXN")

st.metric(label="📉 Total Expenses", value=f"${expenses_total:,} MXN")