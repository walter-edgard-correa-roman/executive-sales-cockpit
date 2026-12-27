import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Executive Sales Cockpit",
    page_icon="📊",
    layout="wide",
)

ALTURA_BASE = 235
ALTURA_AMPLIADA = 380

PLOT_CONFIG = {
    "displaylogo": False,
    "displayModeBar": False,
    "scrollZoom": True,
    "doubleClick": "reset",
}

if "grafico_ampliado" not in st.session_state:
    st.session_state.grafico_ampliado = None

if "modo_claro" not in st.session_state:
    st.session_state.modo_claro = False  # Default: dunkel

SECCIONES = [
    "📊 1. Cockpit & Ziele",
    "🗺️ 2. Märkte & Karte",
    "🧩 3. Produkte & Saisonalität",
    "📈 4. Trends & Details",
]
if "seccion_activa" not in st.session_state:
    st.session_state.seccion_activa = SECCIONES[0]

_estado_claro_prev = st.session_state.get("modo_claro", False)
_toggle_label = (
    "Zum dunkleren Hintergrund" if _estado_claro_prev else "Zum helleren Hintergrund"
)

with st.sidebar:
    st.toggle(_toggle_label, key="modo_claro")

CLARO = st.session_state.modo_claro

if not CLARO:
    BG = "#0E1116"
    SIDEBAR_BG = "#141820"
    CARD = "#161B24"
    TEXT = "#F8FAFC"
    SUBTEXT = "#CBD5E1"
    BORDER = "#2A303C"
    GRID = "#262E3D"
    AXIS = "#94A3B8"
    PLOT_TEMPLATE = "plotly_dark"
    LINE_AXIS = "#475569"
    ORO = "#F5B700"
    PLATA = "#94A3B8"
    TEAL = "#2DD4BF"
    PALETA_ANOS = ["#64748B", "#94A3B8", "#CBD5E1", "#F5B700"]
    HEAT_SCALE = [[0, "#1E2430"], [0.5, "#64748B"], [1, "#F5B700"]]
    MAP_SCALE = [[0, "#1E293B"], [0.5, "#0F766E"], [1, "#F5B700"]]
    TM_SCALE = [[0, "#1E293B"], [0.4, "#334155"], [0.7, "#0F766E"], [1, "#B45309"]]
    TM_TXT = "#FFFFFF"
    INPUT_BG = "#1E2430"
    POPUP_BG = "#161B24"
    POPUP_TXT = "#F8FAFC"
    TAG_BG = "#2D3748"
    TAG_TXT = "#FFFFFF"
    TAG_BD = "#4A5568"
    BTN_BG = "#1E2430"
    BTN_TXT = "#F8FAFC"
    BTN_BD = "#475569"
    TRACK_BG = "#1E2430"
    HOVER_ROW = "#1E2430"
    TARGET_LINE = "#F8FAFC"
    SCHEME = "dark"
else:
    BG = "#F8FAFC"
    SIDEBAR_BG = "#F1F5F9"
    CARD = "#FFFFFF"
    TEXT = "#0F172A"
    SUBTEXT = "#334155"
    BORDER = "#CBD5E1"
    GRID = "#E2E8F0"
    AXIS = "#334155"
    PLOT_TEMPLATE = "plotly_white"
    LINE_AXIS = "#94A3B8"
    ORO = "#D97706"
    PLATA = "#475569"
    TEAL = "#0F766E"
    PALETA_ANOS = ["#94A3B8", "#64748B", "#334155", "#D97706"]
    HEAT_SCALE = [[0, "#F1F5F9"], [0.5, "#CBD5E1"], [1, "#D97706"]]
    MAP_SCALE = [[0, "#E2E8F0"], [0.5, "#94A3B8"], [1, "#D97706"]]
    TM_SCALE = [[0, "#E2E8F0"], [0.5, "#94A3B8"], [1, "#F59E0B"]]
    TM_TXT = "#0F172A"
    INPUT_BG = "#FFFFFF"
    POPUP_BG = "#FFFFFF"
    POPUP_TXT = "#0F172A"
    TAG_BG = "#FFFFFF"
    TAG_TXT = "#0F172A"
    TAG_BD = "#94A3B8"
    BTN_BG = "#FFFFFF"
    BTN_TXT = "#0F172A"
    BTN_BD = "#CBD5E1"
    TRACK_BG = "#E2E8F0"
    HOVER_ROW = "#F1F5F9"
    TARGET_LINE = "#0F172A"
    SCHEME = "light"

st.markdown(
    f"""
    <style>
    :root {{
        color-scheme: {SCHEME} !important;
        --primary-color: #334155;
        --background-color: {BG};
        --secondary-background-color: {CARD};
        --text-color: {TEXT};
    }}
    html, body, .stApp {{
        color-scheme: {SCHEME} !important;
        background-color: {BG} !important;
        color: {TEXT} !important;
    }}
    header[data-testid="stHeader"] {{
        background-color: {BG} !important;
        border-bottom: 1px solid {BORDER};
        height: 2.2rem;
    }}
    .block-container {{
        padding-top: 2.2rem;
        padding-bottom: 0.45rem;
        max-width: 100%;
    }}
    h1 {{
        font-size: 1.3rem !important;
        line-height: 1.15 !important;
        margin: 0 !important;
        white-space: nowrap;
        color: {TEXT} !important;
    }}

    section[data-testid="stSidebar"] {{
        background-color: {SIDEBAR_BG} !important;
        border-right: 1px solid {BORDER};
    }}
    section[data-testid="stSidebar"] *,
    section[data-testid="stSidebar"] li,
    section[data-testid="stSidebar"] code {{
        color: {SUBTEXT} !important;
    }}

    /* ===== SIDEBAR COLLAPSE / EXPAND ICONS (<< / >>) ===== */
    div[data-testid="stSidebarCollapsedControl"],
    div[data-testid="collapsedControl"],
    div[data-testid="stSidebarCollapseButton"],
    div[data-testid="stSidebarHeader"],
    [data-testid="stExpandSidebarButton"] {{
        background-color: transparent !important;
    }}
    div[data-testid="stSidebarCollapsedControl"] button,
    div[data-testid="collapsedControl"] button,
    div[data-testid="stSidebarCollapseButton"] button,
    div[data-testid="stSidebarHeader"] button,
    [data-testid="stExpandSidebarButton"] button,
    button[data-testid="stBaseButton-headerNoPadding"],
    button[data-testid="stBaseButton-header"],
    button[kind="headerNoPadding"],
    button[kind="header"] {{
        background-color: {CARD} !important;
        color: {TEXT} !important;
        -webkit-text-fill-color: {TEXT} !important;
        border: 1px solid {BORDER} !important;
        border-radius: 6px !important;
        opacity: 1 !important;
        visibility: visible !important;
    }}
    div[data-testid="stSidebarCollapsedControl"] button *,
    div[data-testid="collapsedControl"] button *,
    div[data-testid="stSidebarCollapseButton"] button *,
    div[data-testid="stSidebarHeader"] button *,
    [data-testid="stExpandSidebarButton"] button *,
    button[data-testid="stBaseButton-headerNoPadding"] *,
    button[data-testid="stBaseButton-header"] *,
    button[kind="headerNoPadding"] *,
    button[kind="header"] *,
    [data-testid="stIconMaterial"] {{
        color: {TEXT} !important;
        -webkit-text-fill-color: {TEXT} !important;
        fill: {TEXT} !important;
        stroke: {TEXT} !important;
        opacity: 1 !important;
        visibility: visible !important;
    }}
    div[data-testid="stSidebarCollapsedControl"] button:hover,
    div[data-testid="collapsedControl"] button:hover,
    div[data-testid="stSidebarCollapseButton"] button:hover,
    div[data-testid="stSidebarHeader"] button:hover,
    [data-testid="stExpandSidebarButton"] button:hover,
    button[data-testid="stBaseButton-headerNoPadding"]:hover,
    button[data-testid="stBaseButton-header"]:hover {{
        background-color: {'#2A303C' if not CLARO else '#E2E8F0'} !important;
        border-color: {BTN_BD} !important;
    }}

    /* ===== NAVIGATION (Radio-Pills) ===== */
    div[data-testid="stRadio"] > div[role="radiogroup"] {{
        background-color: {CARD} !important;
        border: 1px solid {BORDER} !important;
        border-radius: 8px !important;
        padding: 6px 10px !important;
        display: flex !important;
        flex-wrap: wrap !important;
        gap: 14px !important;
    }}
    div[data-testid="stRadio"] label {{
        background-color: transparent !important;
        margin: 0 !important;
        padding: 2px 4px !important;
    }}
    div[data-testid="stRadio"] label *,
    div[data-testid="stRadio"] label p,
    div[data-testid="stRadio"] label span,
    div[data-testid="stRadio"] label div {{
        color: {TEXT} !important;
        -webkit-text-fill-color: {TEXT} !important;
        font-weight: 600 !important;
        font-size: 0.86rem !important;
    }}
    div[data-testid="stRadio"] input[type="radio"] {{
        accent-color: {ORO} !important;
    }}

    /* ===== Labels ohne Hintergrundkasten ===== */
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] div[data-testid="stWidgetLabel"],
    section[data-testid="stSidebar"] div[data-testid="stWidgetLabel"] * {{
        background-color: transparent !important;
        background: transparent !important;
        color: {TEXT} !important;
        -webkit-text-fill-color: {TEXT} !important;
    }}

    /* ===== DATE INPUT ===== */
    section[data-testid="stSidebar"] div[data-testid="stDateInput"] div,
    section[data-testid="stSidebar"] div[data-testid="stDateInput"] span {{
        background-color: {INPUT_BG} !important;
        color: {TEXT} !important;
        -webkit-text-fill-color: {TEXT} !important;
        border-color: {BORDER} !important;
        box-shadow: none !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stDateInput"] input {{
        background-color: transparent !important;
        color: {TEXT} !important;
        -webkit-text-fill-color: {TEXT} !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stDateInput"] svg,
    section[data-testid="stSidebar"] div[data-testid="stDateInput"] svg * {{
        color: #EF4444 !important;
        stroke: #EF4444 !important;
        fill: none !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stDateInput"] svg circle {{
        fill: #EF4444 !important;
        stroke: #EF4444 !important;
    }}

    /* ===== MULTISELECT ===== */
    section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] div,
    section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] span {{
        background-color: {INPUT_BG} !important;
        color: {TEXT} !important;
        -webkit-text-fill-color: {TEXT} !important;
        border-color: {BORDER} !important;
        box-shadow: none !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] input {{
        background-color: transparent !important;
        color: {TEXT} !important;
        -webkit-text-fill-color: {TEXT} !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] svg {{
        color: {SUBTEXT} !important;
        fill: {SUBTEXT} !important;
        stroke: {SUBTEXT} !important;
    }}

    /* ===== TAGS ===== */
    section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] div[data-baseweb="tag"],
    section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] span[data-baseweb="tag"],
    section[data-testid="stSidebar"] div[data-baseweb="tag"],
    section[data-testid="stSidebar"] span[data-baseweb="tag"] {{
        background-color: {TAG_BG} !important;
        background: {TAG_BG} !important;
        color: {TAG_TXT} !important;
        -webkit-text-fill-color: {TAG_TXT} !important;
        border: 1px solid {TAG_BD} !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
        box-shadow: none !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] div[data-baseweb="tag"] *,
    section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] span[data-baseweb="tag"] *,
    section[data-testid="stSidebar"] div[data-baseweb="tag"] *,
    section[data-testid="stSidebar"] span[data-baseweb="tag"] * {{
        background-color: {TAG_BG} !important;
        background: {TAG_BG} !important;
        color: {TAG_TXT} !important;
        -webkit-text-fill-color: {TAG_TXT} !important;
        border: none !important;
        box-shadow: none !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] div[data-baseweb="tag"] svg,
    section[data-testid="stSidebar"] div[data-testid="stMultiSelect"] div[data-baseweb="tag"] svg *,
    section[data-testid="stSidebar"] span[data-baseweb="tag"] svg,
    section[data-testid="stSidebar"] span[data-baseweb="tag"] svg * {{
        color: {TAG_TXT} !important;
        fill: {TAG_TXT} !important;
        stroke: {TAG_TXT} !important;
        opacity: 0.75 !important;
    }}

    /* ===== NUMBER INPUT (Ziele) ===== */
    section[data-testid="stSidebar"] div[data-testid="stNumberInput"] div,
    section[data-testid="stSidebar"] div[data-testid="stNumberInput"] input {{
        background-color: {INPUT_BG} !important;
        color: {TEXT} !important;
        -webkit-text-fill-color: {TEXT} !important;
        border-color: {BORDER} !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stNumberInput"] button {{
        background-color: {CARD} !important;
        color: {TEXT} !important;
        border-color: {BORDER} !important;
    }}

    /* ===== DROPDOWN POPUP ===== */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    div[data-baseweb="popover"] ul,
    div[data-baseweb="popover"] li,
    div[role="listbox"],
    div[role="option"] {{
        background-color: {POPUP_BG} !important;
        color: {POPUP_TXT} !important;
    }}
    div[data-baseweb="popover"] li *,
    div[data-baseweb="popover"] ul *,
    div[role="listbox"] *,
    div[role="option"] * {{
        background-color: transparent !important;
        color: {POPUP_TXT} !important;
        -webkit-text-fill-color: {POPUP_TXT} !important;
    }}
    div[role="option"]:hover,
    div[data-baseweb="popover"] li:hover {{
        background-color: {'#2A303C' if not CLARO else '#E2E8F0'} !important;
    }}

    /* ===== TOGGLE ===== */
    section[data-testid="stSidebar"] div[data-testid="stToggle"] label,
    section[data-testid="stSidebar"] div[data-testid="stToggle"] p,
    section[data-testid="stSidebar"] div[data-testid="stToggle"] div {{
        color: {TEXT} !important;
        background-color: transparent !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stToggle"] [data-baseweb="checkbox"] > div:first-child,
    section[data-testid="stSidebar"] div[data-testid="stToggle"] [role="switch"] {{
        background-color: #334155 !important;
        border: 1px solid #64748B !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stToggle"] [data-baseweb="checkbox"] > div:first-child > div,
    section[data-testid="stSidebar"] div[data-testid="stToggle"] [role="switch"] > div {{
        background-color: #F8FAFC !important;
    }}

    /* ===== KPIs ===== */
    div[data-testid="stMetric"] {{
        background-color: {CARD};
        border: 1px solid {BORDER};
        border-top: 2px solid {ORO};
        border-radius: 6px;
        padding: 3px 8px;
    }}
    [data-testid="stMetricLabel"], [data-testid="stMetricLabel"] * {{
        color: {TEXT} !important;
        font-size: 0.7rem !important;
        font-weight: 600 !important;
    }}
    [data-testid="stMetricValue"], [data-testid="stMetricValue"] * {{
        color: {TEXT} !important;
        font-size: 0.98rem !important;
        font-weight: 700 !important;
    }}

    div[data-testid="stPlotlyChart"] {{
        background-color: {CARD};
        border: 1px solid {BORDER};
        border-radius: 8px;
        padding: 2px 4px;
        margin-top: -0.25rem !important;
    }}

    /* ===== BUTTONS ===== */
    div[data-testid="stButton"] {{
        display: flex;
        justify-content: flex-start;
        align-items: center;
        margin: 0 !important;
        padding: 0 !important;
    }}
    html body div[data-testid="stButton"] > button,
    html body button[data-testid^="stBaseButton"] {{
        background-color: {BTN_BG} !important;
        background: {BTN_BG} !important;
        color: {BTN_TXT} !important;
        -webkit-text-fill-color: {BTN_TXT} !important;
        border: 1px solid {BTN_BD} !important;
        border-radius: 4px !important;
        min-width: 3.5rem !important;
        width: auto !important;
        height: 1.65rem !important;
        min-height: 1.65rem !important;
        padding: 0.1rem 0.55rem !important;
        font-size: 0.72rem !important;
        font-weight: 600 !important;
        line-height: 1 !important;
        white-space: nowrap !important;
        box-shadow: none !important;
    }}
    html body div[data-testid="stButton"] > button *,
    html body button[data-testid^="stBaseButton"] * {{
        background-color: transparent !important;
        color: {BTN_TXT} !important;
        -webkit-text-fill-color: {BTN_TXT} !important;
        fill: {BTN_TXT} !important;
        stroke: {BTN_TXT} !important;
    }}
    html body div[data-testid="stButton"] > button:hover,
    html body button[data-testid^="stBaseButton"]:hover {{
        background-color: {'#2A303C' if not CLARO else '#E2E8F0'} !important;
        border-color: {BTN_BD} !important;
    }}

    /* ===== EXPANDER ===== */
    div[data-testid="stExpander"] {{
        background-color: {CARD} !important;
        border: 1px solid {BORDER} !important;
        border-radius: 8px !important;
    }}
    div[data-testid="stExpander"] details,
    div[data-testid="stExpander"] summary {{
        background-color: {CARD} !important;
        color: {TEXT} !important;
        border-color: {BORDER} !important;
    }}
    div[data-testid="stExpander"] summary *,
    div[data-testid="stExpander"] summary p,
    div[data-testid="stExpander"] summary span,
    div[data-testid="stExpander"] summary svg {{
        color: {TEXT} !important;
        fill: {TEXT} !important;
        stroke: {TEXT} !important;
    }}
    div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {{
        background-color: {CARD} !important;
        color: {TEXT} !important;
    }}

    /* ===== EIGENE HTML-TABELLE (Dunkel & Hell) ===== */
    .cockpit-table-wrap {{
        width: 100%;
        overflow-x: auto;
        border: 1px solid {BORDER};
        border-radius: 8px;
        background-color: {CARD};
        margin-top: 6px;
    }}
    table.cockpit-table {{
        width: 100%;
        border-collapse: collapse;
        font-size: 0.84rem;
        color: {TEXT};
        background-color: {CARD};
    }}
    table.cockpit-table thead th {{
        background-color: {TRACK_BG};
        color: {SUBTEXT};
        font-weight: 700;
        text-align: left;
        padding: 10px 12px;
        border-bottom: 1px solid {BORDER};
        white-space: nowrap;
    }}
    table.cockpit-table tbody td {{
        background-color: {CARD};
        color: {TEXT};
        padding: 9px 12px;
        border-bottom: 1px solid {BORDER};
        white-space: nowrap;
    }}
    table.cockpit-table tbody tr:last-child td {{
        border-bottom: none;
    }}
    table.cockpit-table tbody tr:hover td {{
        background-color: {HOVER_ROW};
    }}
    table.cockpit-table th.num,
    table.cockpit-table td.num {{
        text-align: right;
    }}

    div[data-testid="stDownloadButton"] > button {{
        background-color: {CARD};
        color: {TEXT} !important;
        border: 1px solid {BORDER};
        border-radius: 5px;
        font-size: 0.72rem;
        font-weight: 600;
        padding: 0.22rem 0.55rem;
    }}
    div[data-testid="stDownloadButton"] > button:hover {{
        border-color: {ORO};
        color: {ORO} !important;
    }}

    /* ===== BULLET TARGET CARDS ===== */
    .target-card {{
        background-color: {CARD};
        border: 1px solid {BORDER};
        border-radius: 8px;
        padding: 12px 16px;
        margin-bottom: 8px;
    }}
    .target-title {{
        font-size: 0.82rem;
        font-weight: 600;
        color: {SUBTEXT};
        margin-bottom: 6px;
    }}
    .target-values {{
        display: flex;
        justify-content: space-between;
        font-size: 0.9rem;
        font-weight: 700;
        color: {TEXT};
        margin-bottom: 10px;
    }}
    .bullet-track {{
        position: relative;
        width: 100%;
        height: 12px;
        background-color: {TRACK_BG};
        border-radius: 6px;
        margin-bottom: 8px;
    }}
    .bullet-fill {{
        position: absolute;
        left: 0;
        top: 0;
        bottom: 0;
        border-radius: 6px;
    }}
    .bullet-target-line {{
        position: absolute;
        top: -4px;
        bottom: -4px;
        width: 3px;
        background-color: {TARGET_LINE};
        border-radius: 2px;
        transform: translateX(-50%);
        z-index: 3;
    }}
    .target-sub {{
        font-size: 0.75rem;
        color: {SUBTEXT};
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


def formato_corto(valor: float) -> str:
    abs_v = abs(valor)
    if abs_v >= 1_000_000_000:
        return f"{valor / 1_000_000_000:.2f} Mrd."
    if abs_v >= 1_000_000:
        return f"{valor / 1_000_000:.1f} Mio."
    if abs_v >= 1_000:
        return f"{valor / 1_000:.1f} Tsd."
    return f"{valor:,.0f}"


def estilo_fig(
    fig,
    ampliado: bool = False,
    leyenda: bool = True,
    margen_arriba: int | None = None,
    margen_abajo: int | None = None,
    altura: int | None = None,
):
    h = altura if altura is not None else (ALTURA_AMPLIADA if ampliado else ALTURA_BASE)
    mt = 54 if margen_arriba is None else margen_arriba
    mb = (68 if not ampliado else 78) if margen_abajo is None else margen_abajo

    fig.update_layout(
        template=PLOT_TEMPLATE,
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        height=h,
        dragmode="zoom",
        font=dict(family="Arial, sans-serif", size=11 if ampliado else 8.5, color=TEXT),
        title=dict(text=""),
        showlegend=leyenda,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.08,
            xanchor="left",
            x=0.0,
            font=dict(size=9.5 if ampliado else 7.5, color=SUBTEXT),
            bgcolor="rgba(0,0,0,0)",
            title=dict(text=""),
        ),
        margin=dict(t=mt, b=mb, l=78 if not ampliado else 95, r=16 if not ampliado else 20),
        hovermode="closest",
    )
    fig.update_xaxes(
        gridcolor=GRID,
        linecolor=LINE_AXIS,
        tickcolor=LINE_AXIS,
        color=AXIS,
        tickfont=dict(size=9.5 if ampliado else 8, color=AXIS),
        title_font=dict(color=AXIS),
        title_text="",
        automargin=True,
        fixedrange=False,
    )
    fig.update_yaxes(
        gridcolor=GRID,
        linecolor=LINE_AXIS,
        tickcolor=LINE_AXIS,
        color=AXIS,
        tickfont=dict(size=9.5 if ampliado else 8, color=AXIS),
        title_font=dict(color=AXIS),
        title_text="",
        automargin=True,
        fixedrange=False,
    )
    return fig


def alternar_ampliado(clave: str):
    if st.session_state.grafico_ampliado == clave:
        st.session_state.grafico_ampliado = None
    else:
        st.session_state.grafico_ampliado = clave


def _al_cambiar_seccion():
    st.session_state.grafico_ampliado = None


def render_tarjeta(
    destino,
    clave: str,
    titulo: str,
    fig,
    leyenda: bool = True,
    margen_arriba: int | None = None,
    margen_abajo: int | None = None,
    altura: int | None = None,
    post_fn=None,
):
    ampliado = st.session_state.grafico_ampliado == clave
    with destino:
        c_tit, c_btn = st.columns([6.8, 3.2], gap="small")
        c_tit.markdown(
            f"<div style='line-height:1.75;margin-bottom:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:{TEXT};'><strong>{titulo}</strong></div>",
            unsafe_allow_html=True,
        )
        label = "zurück" if ampliado else "öffnen"
        c_btn.button(
            label,
            key=f"btn_{clave}",
            help="Zurück" if ampliado else "Vergrößern",
            on_click=alternar_ampliado,
            args=(clave,),
        )
        fig_out = estilo_fig(
            fig,
            ampliado=ampliado,
            leyenda=leyenda,
            margen_arriba=margen_arriba,
            margen_abajo=margen_abajo,
            altura=altura,
        )
        if post_fn is not None:
            post_fn(fig_out)
        st.plotly_chart(
            fig_out,
            width="stretch",
            config=PLOT_CONFIG,
        )


def build_bullet_card_html(
    title: str,
    ist: float,
    ziel: float,
    farbe: str,
    ist_txt: str,
    ziel_txt: str,
    pct: float,
) -> str:
    delta = pct - 100.0
    status = f"+{delta:.1f}% über Ziel" if delta >= 0 else f"{delta:.1f}% unter Ziel"

    scale = max(ist, ziel) * 1.12 if max(ist, ziel) > 0 else 1.0
    fill_pct = max(0.0, min(100.0, (ist / scale) * 100.0)) if scale > 0 else 0.0
    target_pct = max(0.0, min(100.0, (ziel / scale) * 100.0)) if scale > 0 else 0.0

    return f"""
    <div class="target-card">
        <div class="target-title">{title}</div>
        <div class="target-values">
            <span>Ist: {ist_txt}</span>
            <span>Ziel: {ziel_txt}</span>
        </div>
        <div class="bullet-track" title="Ziellinie: {ziel_txt}">
            <div class="bullet-fill" style="width:{fill_pct:.2f}%; background-color:{farbe};"></div>
            <div class="bullet-target-line" style="left:{target_pct:.2f}%;"></div>
        </div>
        <div class="target-sub">Erreichung: <strong>{pct:.1f}%</strong> ({status})</div>
    </div>
    """


@st.cache_data
def cargar_datos():
    ventas = pd.read_csv("daily_sales.csv")
    comercios = pd.read_csv("retailers.csv")
    productos = pd.read_csv("products.csv")
    metodos = pd.read_csv("methods.csv")

    ventas["Date"] = pd.to_datetime(ventas["Date"], errors="coerce")

    df = (
        ventas.merge(comercios, on="Retailer code", how="left")
        .merge(productos, on="Product number", how="left", suffixes=("_venta", "_prod"))
        .merge(metodos, on="Order method code", how="left")
    )

    df["Umsatz"] = df["Quantity"] * df["Unit sale price"]
    df["Kosten"] = df["Quantity"] * df["Unit cost"]
    df["Gewinn"] = df["Umsatz"] - df["Kosten"]
    df["Jahr"] = df["Date"].dt.year.astype("Int64")
    df["Monat_nr"] = df["Date"].dt.month
    df["Monat"] = df["Date"].dt.to_period("M").dt.to_timestamp()
    return df


df = cargar_datos()

# =========================================================
# SEITENLEISTE
# =========================================================
st.sidebar.header("Filter")

fechas_validas = df["Date"].dropna()
min_f, max_f = fechas_validas.min().date(), fechas_validas.max().date()
rango_fechas = st.sidebar.date_input(
    "Zeitraum",
    value=(min_f, max_f),
    min_value=min_f,
    max_value=max_f,
    key="w_zeitraum",
)

lander = sorted(df["Country"].dropna().unique())
sel_lander = st.sidebar.multiselect("Land", lander, key="w_lander")

linien = sorted(df["Product line"].dropna().unique())
sel_linien = st.sidebar.multiselect("Produktlinie", linien, key="w_linien")

kanale = sorted(df["Order method type"].dropna().unique())
sel_kanale = st.sidebar.multiselect("Vertriebskanal", kanale, key="w_kanaele")

st.sidebar.divider()
st.sidebar.caption("Unternehmensziele (Cockpit)")
umsatz_ziel_mio = st.sidebar.number_input(
    "Umsatzziel (Mio.)", min_value=10.0, max_value=5000.0, value=1500.0, step=50.0, key="ziel_umsatz"
)
gewinn_ziel_mio = st.sidebar.number_input(
    "Gewinnziel (Mio.)", min_value=5.0, max_value=3000.0, value=600.0, step=25.0, key="ziel_gewinn"
)
marge_ziel_pct = st.sidebar.number_input(
    "Margenziel (%)", min_value=5.0, max_value=90.0, value=40.0, step=1.0, key="ziel_marge"
)

f_df = df.copy()
if isinstance(rango_fechas, (list, tuple)) and len(rango_fechas) == 2:
    f_inicio, f_fin = pd.to_datetime(rango_fechas[0]), pd.to_datetime(rango_fechas[1])
    f_df = f_df[f_df["Date"].between(f_inicio, f_fin, inclusive="both")]
if sel_lander:
    f_df = f_df[f_df["Country"].isin(sel_lander)]
if sel_linien:
    f_df = f_df[f_df["Product line"].isin(sel_linien)]
if sel_kanale:
    f_df = f_df[f_df["Order method type"].isin(sel_kanale)]

# =========================================================
# FILTER-DIAGNOSE
# =========================================================
fehlende_lander = []
if sel_lander:
    vorhandene_lander = set(f_df["Country"].dropna().unique())
    fehlende_lander = [c for c in sel_lander if c not in vorhandene_lander]

fehlende_linien = []
if sel_linien:
    vorhandene_linien = set(f_df["Product line"].dropna().unique())
    fehlende_linien = [x for x in sel_linien if x not in vorhandene_linien]

fehlende_kanale = []
if sel_kanale:
    vorhandene_kanale = set(f_df["Order method type"].dropna().unique())
    fehlende_kanale = [x for x in sel_kanale if x not in vorhandene_kanale]

hinweise = []
if fehlende_lander:
    hinweise.append("Land: " + ", ".join(fehlende_lander))
if fehlende_linien:
    hinweise.append("Produktlinie: " + ", ".join(fehlende_linien))
if fehlende_kanale:
    hinweise.append("Vertriebskanal: " + ", ".join(fehlende_kanale))

if hinweise:
    st.sidebar.warning(
        "0 Datensätze in aktueller Filterkombination für → " + " | ".join(hinweise)
    )

st.sidebar.divider()
st.sidebar.caption("Nachvollziehbarkeit (Rohdaten)")
st.sidebar.markdown(
    f"- Rohdatensätze: **{len(df):,}**\n"
    f"- Ungültige Daten (NaT): **{int(df['Date'].isna().sum()):,}**\n"
    f"- Ohne Land nach Merge: **{int(df['Country'].isna().sum()):,}**"
)

# =========================================================
# KOPFZEILE
# =========================================================
st.title("Executive Sales Cockpit (Management)")
caption_extra = (
    f"  |  0 Treffer: {', '.join(fehlende_lander)}" if fehlende_lander else ""
)
st.caption(
    f"Datensätze: {len(f_df):,} / {len(df):,}  |  "
    f"Länder: {f_df['Country'].nunique()}  |  "
    f"Produkte: {f_df['Product number'].nunique()}  |  "
    "Mit „öffnen“ / „zurück“ jedes Diagramm fokussieren"
    + caption_extra
)

if f_df.empty:
    st.warning("Für die gewählte Filterkombination gibt es keine Datensätze. Bitte Filter anpassen.")
    st.stop()

# =========================================================
# KPI & ZIELE BERECHNEN
# =========================================================
umsatz = float(f_df["Umsatz"].sum())
kosten = float(f_df["Kosten"].sum())
gewinn = float(f_df["Gewinn"].sum())
einheiten = float(f_df["Quantity"].sum())
marge = (gewinn / umsatz * 100) if umsatz != 0 else 0.0
umsatz_zeile = (umsatz / len(f_df)) if len(f_df) else 0.0

k1, k2, k3, k4, k5, k6 = st.columns(6)
k1.metric("Umsatz", formato_corto(umsatz), help=f"Exakt: {umsatz:,.2f}")
k2.metric("Gesamtkosten", formato_corto(kosten), help=f"Exakt: {kosten:,.2f}")
k3.metric("Nettogewinn", formato_corto(gewinn), help=f"Exakt: {gewinn:,.2f}")
k4.metric("Bruttomarge", f"{marge:.2f}%", help=f"Exakt: {marge:.4f}%")
k5.metric("Stückzahl", formato_corto(einheiten), help=f"Exakt: {einheiten:,.0f}")
k6.metric("Umsatz / Zeile", f"{umsatz_zeile:,.0f}", help=f"Exakt: {umsatz_zeile:,.2f}")

# =========================================================
# DIAGRAMME VORBEREITEN
# =========================================================
umsatz_monat = (
    f_df.dropna(subset=["Monat"])
    .groupby("Monat", as_index=False)[["Umsatz", "Gewinn"]]
    .sum()
    .sort_values("Monat")
)
fig_mes = px.line(
    umsatz_monat, x="Monat", y=["Umsatz", "Gewinn"],
    color_discrete_sequence=[ORO, PLATA],
)
fig_mes.for_each_trace(lambda t: t.update(name="Umsatz" if t.name == "Umsatz" else "Gewinn"))
fig_mes.update_traces(hovertemplate="%{y:,.0f}<extra>%{fullData.name}</extra>")

fig_wfall = go.Figure(
    go.Waterfall(
        name="Ergebnis",
        orientation="v",
        measure=["absolute", "relative", "total"],
        x=["Umsatz", "Kosten", "Nettogewinn"],
        textposition="outside",
        text=[formato_corto(umsatz), f"-{formato_corto(kosten)}", formato_corto(gewinn)],
        y=[umsatz, -kosten, gewinn],
        connector={"line": {"color": AXIS, "width": 1}},
        increasing={"marker": {"color": ORO}},
        decreasing={"marker": {"color": PLATA}},
        totals={"marker": {"color": TEAL}},
        hovertemplate="%{x}: %{y:,.0f}<extra></extra>",
    )
)

top_lander = (
    f_df.groupby("Country", as_index=False)["Gewinn"]
    .sum().sort_values("Gewinn", ascending=False).head(10)
)
if not top_lander.empty:
    total_top = top_lander["Gewinn"].sum()
    top_lander["Kum_%"] = (top_lander["Gewinn"].cumsum() / total_top * 100) if total_top else 0
    fig_pareto = go.Figure()
    fig_pareto.add_trace(go.Bar(
        x=top_lander["Country"],
        y=top_lander["Gewinn"],
        name="Gewinn",
        marker_color=ORO,
        hovertemplate="%{x}: %{y:,.0f}<extra>Gewinn</extra>",
    ))
    fig_pareto.add_trace(go.Scatter(
        x=top_lander["Country"],
        y=top_lander["Kum_%"],
        name="Kumuliert %",
        yaxis="y2",
        mode="lines+markers",
        line=dict(color=TEAL, width=2),
        marker=dict(size=5),
        hovertemplate="%{x}: %{y:.1f}%<extra>Kumuliert</extra>",
    ))
    fig_pareto.add_hline(y=80, line_dash="dot", line_color=PLATA, secondary_y=True)
    fig_pareto.update_layout(yaxis2=dict(overlaying="y", side="right", range=[0, 105]))
else:
    fig_pareto = go.Figure()

tm_pais_df = f_df.groupby("Country", as_index=False)["Gewinn"].sum().sort_values("Gewinn", ascending=False)
if not tm_pais_df.empty:
    tm_pais_df["Label"] = tm_pais_df["Country"] + "<br>" + tm_pais_df["Gewinn"].apply(formato_corto)
    fig_tm_pais = px.treemap(
        tm_pais_df,
        path=["Label"],
        values="Gewinn",
        color="Gewinn",
        color_continuous_scale=TM_SCALE,
    )
    fig_tm_pais.update_traces(
        textinfo="label",
        textfont=dict(color=TM_TXT, size=13),
        marker=dict(line=dict(color=CARD, width=2)),
        hovertemplate="%{label}<extra>Gewinn</extra>",
    )
    fig_tm_pais.update_layout(coloraxis_showscale=False, margin=dict(t=10, b=10, l=10, r=10))
else:
    fig_tm_pais = go.Figure()

map_df = f_df.groupby("Country", as_index=False)[["Gewinn", "Umsatz"]].sum()
MAP_LOC = {"Korea": "South Korea", "Russia": "Russian Federation", "Czech Republic": "Czechia"}
map_df["Country_loc"] = map_df["Country"].replace(MAP_LOC)
fig_map = px.choropleth(
    map_df,
    locations="Country_loc",
    locationmode="country names",
    color="Gewinn",
    hover_name="Country",
    hover_data={"Umsatz": ":,.0f", "Gewinn": ":,.0f", "Country_loc": False},
    color_continuous_scale=MAP_SCALE,
)
fig_map.update_geos(
    showframe=False,
    showcoastlines=True,
    coastlinecolor=BORDER,
    landcolor=TRACK_BG,
    oceancolor=CARD,
    showcountries=True,
    countrycolor=BORDER,
    bgcolor=CARD,
    projection_type="natural earth",
)
fig_map.update_layout(
    coloraxis_colorbar=dict(
        title=dict(text="Gewinn", font=dict(color=AXIS)),
        tickfont=dict(color=AXIS),
    ),
    margin=dict(t=10, b=10, l=10, r=10),
)

nach_kanal = (
    f_df.groupby("Order method type", as_index=False)["Umsatz"]
    .sum().sort_values("Umsatz", ascending=False)
)
fig_canal = px.bar(
    nach_kanal, x="Order method type", y="Umsatz",
    color_discrete_sequence=[ORO],
)
fig_canal.update_traces(hovertemplate="%{x}: %{y:,.0f}<extra>Umsatz</extra>")

reihenfolge_monate = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
namen_monate = {
    1: "Jan", 2: "Feb", 3: "Mär", 4: "Apr", 5: "Mai", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep", 10: "Okt", 11: "Nov", 12: "Dez",
}
est_df = (
    f_df.dropna(subset=["Jahr", "Monat_nr"])
    .groupby(["Jahr", "Monat_nr"], as_index=False)["Umsatz"].sum()
)
est_df["Monat_label"] = est_df["Monat_nr"].map(namen_monate)
est_df["Jahr_str"] = est_df["Jahr"].astype(str)

if not est_df.empty:
    pivot = est_df.pivot_table(
        index="Monat_label", columns="Jahr_str", values="Umsatz", aggfunc="sum"
    ).reindex([namen_monate[m] for m in reihenfolge_monate])
    fig_heat = px.imshow(
        pivot,
        aspect="auto",
        color_continuous_scale=HEAT_SCALE,
        text_auto=".2s",
    )
    fig_heat.update_layout(coloraxis_showscale=False)
else:
    fig_heat = go.Figure()

zusammenfassung_linie = (
    f_df.groupby("Product line", as_index=False)[["Umsatz", "Kosten", "Gewinn", "Quantity"]]
    .sum().sort_values("Umsatz", ascending=True)
)
zusammenfassung_linie["Marge_%"] = (
    zusammenfassung_linie["Gewinn"] / zusammenfassung_linie["Umsatz"].replace(0, pd.NA) * 100
).fillna(0).round(1)
zusammenfassung_linie["Text_Umsatz"] = zusammenfassung_linie["Umsatz"].apply(formato_corto)
zusammenfassung_linie["Text_Marge"] = zusammenfassung_linie["Marge_%"].apply(lambda x: f"Marge {x:.1f}%")

fig_linea = go.Figure()
fig_linea.add_trace(go.Bar(
    y=zusammenfassung_linie["Product line"],
    x=zusammenfassung_linie["Umsatz"],
    orientation="h",
    marker_color=ORO,
    text=zusammenfassung_linie["Text_Umsatz"] + " | " + zusammenfassung_linie["Text_Marge"],
    textposition="outside",
    cliponaxis=False,
    hovertemplate="%{y}<br>Umsatz: %{x:,.0f}<extra></extra>",
))
if not zusammenfassung_linie.empty:
    max_u = float(zusammenfassung_linie["Umsatz"].max())
    fig_linea.update_xaxes(range=[0, max_u * 1.45])
fig_linea.update_layout(showlegend=False)

nach_jahr = (
    f_df.dropna(subset=["Jahr"])
    .groupby("Jahr", as_index=False)[["Umsatz", "Gewinn"]]
    .sum().sort_values("Jahr")
)
nach_jahr["Jahr_str"] = nach_jahr["Jahr"].astype(str)
fig_anio = px.bar(
    nach_jahr, x="Jahr_str", y=["Umsatz", "Gewinn"], barmode="group",
    color_discrete_sequence=[ORO, PLATA],
)
fig_anio.for_each_trace(lambda t: t.update(name="Umsatz" if t.name == "Umsatz" else "Gewinn"))
fig_anio.update_traces(hovertemplate="%{y:,.0f}<extra>%{fullData.name}</extra>")

fig_est = px.line(
    est_df, x="Monat_label", y="Umsatz", color="Jahr_str", markers=True,
    category_orders={"Monat_label": [namen_monate[m] for m in reihenfolge_monate]},
    color_discrete_sequence=PALETA_ANOS,
)
fig_est.update_layout(
    legend=dict(
        orientation="h",
        yanchor="top",
        y=0.98,
        xanchor="center",
        x=0.5,
        font=dict(size=8),
        bgcolor="rgba(0,0,0,0)",
        itemwidth=30,
        tracegroupgap=0,
    )
)
fig_est.update_xaxes(tickangle=-45)
fig_est.update_traces(hovertemplate="%{y:,.0f}<extra>%{fullData.name}</extra>")

yoy_rows = []
if not est_df.empty:
    for mon_nr in reihenfolge_monate:
        sub = est_df[est_df["Monat_nr"] == mon_nr].sort_values("Jahr")
        for i in range(1, len(sub)):
            prev_val = sub.iloc[i - 1]["Umsatz"]
            curr_val = sub.iloc[i]["Umsatz"]
            curr_jahr = str(sub.iloc[i]["Jahr"])
            if pd.notna(prev_val) and prev_val > 0 and pd.notna(curr_val):
                yoy_pct = (curr_val - prev_val) / prev_val * 100
                yoy_rows.append({
                    "Monat_nr": mon_nr,
                    "Monat": namen_monate[mon_nr],
                    "Jahr": curr_jahr,
                    "YoY_%": yoy_pct,
                })
yoy_df = pd.DataFrame(yoy_rows)

if not yoy_df.empty:
    yoy_df = yoy_df.sort_values(["Jahr", "Monat_nr"])
    yoy_df["Label"] = yoy_df["Jahr"] + " " + yoy_df["Monat"]
    colors_yoy = [TEAL if v >= 0 else PLATA for v in yoy_df["YoY_%"]]
    fig_yoy = go.Figure(go.Bar(
        x=yoy_df["Label"],
        y=yoy_df["YoY_%"],
        marker_color=colors_yoy,
        hovertemplate="%{x}: %{y:+.1f}%<extra>YoY</extra>",
    ))
    fig_yoy.update_yaxes(ticksuffix="%")
else:
    fig_yoy = go.Figure()
    fig_yoy.add_annotation(
        text="Kein Vorjahresvergleich im gewählten Zeitraum",
        xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False,
        font=dict(color=SUBTEXT, size=11),
    )

# =========================================================
# ZIELE BERECHNEN
# =========================================================
umsatz_ziel = umsatz_ziel_mio * 1_000_000.0
gewinn_ziel = gewinn_ziel_mio * 1_000_000.0

pct_umsatz = (umsatz / umsatz_ziel * 100) if umsatz_ziel > 0 else 0
pct_gewinn = (gewinn / gewinn_ziel * 100) if gewinn_ziel > 0 else 0
pct_marge = (marge / marge_ziel_pct * 100) if marge_ziel_pct > 0 else 0

html_b_umsatz = build_bullet_card_html(
    "Umsatzziel",
    umsatz,
    umsatz_ziel,
    ORO,
    formato_corto(umsatz),
    f"{umsatz_ziel_mio:,.0f} Mio.",
    pct_umsatz,
)
html_b_gewinn = build_bullet_card_html(
    "Gewinnziel",
    gewinn,
    gewinn_ziel,
    TEAL,
    formato_corto(gewinn),
    f"{gewinn_ziel_mio:,.0f} Mio.",
    pct_gewinn,
)
html_b_marge = build_bullet_card_html(
    "Margenziel",
    marge,
    marge_ziel_pct,
    PLATA,
    f"{marge:.2f}%",
    f"{marge_ziel_pct:.1f}%",
    pct_marge,
)

# =========================================================
# TARJETAS REGISTRY
# =========================================================
tarjetas = {
    "wfall": ("Wasserfall: Umsatz – Kosten – Gewinn", fig_wfall, False, 54, 78, ALTURA_BASE, None),
    "mes": ("Monatliche Entwicklung", fig_mes, True, 54, 78, ALTURA_BASE, None),
    "map": ("Weltkarte: Gewinn nach Land", fig_map, False, 20, 20, ALTURA_BASE, None),
    "pareto": ("Top 10 Länder – Pareto-Analyse (80/20)", fig_pareto, True, 54, 78, ALTURA_BASE, None),
    "tm_pais": ("Länder-Treemap (Gewinnverteilung)", fig_tm_pais, False, 20, 20, ALTURA_BASE, None),
    "canal": ("Umsatz nach Vertriebskanal", fig_canal, False, 54, 78, ALTURA_BASE, None),
    "heat": ("Saisonalitäts-Matrix (Umsatz Monat × Jahr)", fig_heat, False, 40, 60, ALTURA_BASE, None),
    "linea": ("Umsatz & Marge nach Produktlinie", fig_linea, False, 54, 70, ALTURA_BASE, None),
    "anio": ("Umsatz und Gewinn pro Jahr", fig_anio, True, 54, 78, ALTURA_BASE, None),
    "est": ("Saisonalität nach Jahr", fig_est, True, 54, 110, ALTURA_BASE, None),
    "yoy": ("Monatliche Umsatzveränderung zum Vorjahr (YoY %)", fig_yoy, False, 54, 95, ALTURA_BASE, None),
}

def estilo_pareto_post(fig):
    fig.update_yaxes(selector=dict(overlaying="y"), showgrid=False, range=[0, 105], ticksuffix="%", color=AXIS, title="")

tarjetas["pareto"] = (
    "Top 10 Länder – Pareto-Analyse (80/20)",
    fig_pareto,
    True,
    54,
    78,
    ALTURA_BASE,
    estilo_pareto_post,
)

# =========================================================
# NAVIGATION
# =========================================================
seccion = st.radio(
    "Bereich wählen",
    SECCIONES,
    key="seccion_activa",
    horizontal=True,
    label_visibility="collapsed",
    on_change=_al_cambiar_seccion,
)

activo = st.session_state.grafico_ampliado
if activo and activo in tarjetas:
    titulo, fig, ley, m_top, m_bot, h, post_fn = tarjetas[activo]
    _, col_foco, _ = st.columns([1, 4, 1])
    render_tarjeta(
        col_foco, activo, titulo, fig, ley,
        margen_arriba=m_top, margen_abajo=m_bot, altura=ALTURA_AMPLIADA, post_fn=post_fn,
    )
else:
    if seccion == SECCIONES[0]:
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(html_b_umsatz, unsafe_allow_html=True)
        with c2:
            st.markdown(html_b_gewinn, unsafe_allow_html=True)
        with c3:
            st.markdown(html_b_marge, unsafe_allow_html=True)

        r1 = st.columns(2)
        for idx, clave in enumerate(["wfall", "mes"]):
            titulo, fig, ley, m_top, m_bot, h, post_fn = tarjetas[clave]
            render_tarjeta(
                r1[idx], clave, titulo, fig, ley,
                margen_arriba=m_top, margen_abajo=m_bot, altura=h, post_fn=post_fn,
            )

    elif seccion == SECCIONES[1]:
        r1 = st.columns([1.2, 1.0])
        titulo, fig, ley, m_top, m_bot, h, post_fn = tarjetas["map"]
        render_tarjeta(
            r1[0], "map", titulo, fig, ley,
            margen_arriba=m_top, margen_abajo=m_bot, altura=h, post_fn=post_fn,
        )
        titulo, fig, ley, m_top, m_bot, h, post_fn = tarjetas["pareto"]
        render_tarjeta(
            r1[1], "pareto", titulo, fig, ley,
            margen_arriba=m_top, margen_abajo=m_bot, altura=h, post_fn=post_fn,
        )
        r2 = st.columns(2)
        for idx, clave in enumerate(["canal", "tm_pais"]):
            titulo, fig, ley, m_top, m_bot, h, post_fn = tarjetas[clave]
            render_tarjeta(
                r2[idx], clave, titulo, fig, ley,
                margen_arriba=m_top, margen_abajo=m_bot, altura=h, post_fn=post_fn,
            )

    elif seccion == SECCIONES[2]:
        r1 = st.columns(2)
        for idx, clave in enumerate(["heat", "linea"]):
            titulo, fig, ley, m_top, m_bot, h, post_fn = tarjetas[clave]
            render_tarjeta(
                r1[idx], clave, titulo, fig, ley,
                margen_arriba=m_top, margen_abajo=m_bot, altura=h, post_fn=post_fn,
            )
        r2 = st.columns(2)
        for idx, clave in enumerate(["anio", "canal"]):
            titulo, fig, ley, m_top, m_bot, h, post_fn = tarjetas[clave]
            render_tarjeta(
                r2[idx], clave, titulo, fig, ley,
                margen_arriba=m_top, margen_abajo=m_bot, altura=h, post_fn=post_fn,
            )

    else:
        r1 = st.columns(2)
        for idx, clave in enumerate(["anio", "est"]):
            titulo, fig, ley, m_top, m_bot, h, post_fn = tarjetas[clave]
            render_tarjeta(
                r1[idx], clave, titulo, fig, ley,
                margen_arriba=m_top, margen_abajo=m_bot, altura=h, post_fn=post_fn,
            )
        r2 = st.columns(2)
        for idx, clave in enumerate(["yoy", "mes"]):
            titulo, fig, ley, m_top, m_bot, h, post_fn = tarjetas[clave]
            render_tarjeta(
                r2[idx], clave, titulo, fig, ley,
                margen_arriba=m_top, margen_abajo=m_bot, altura=h, post_fn=post_fn,
            )

        entwicklung = (
            f_df.dropna(subset=["Jahr"])
            .groupby(["Product line", "Jahr"], as_index=False)[["Umsatz", "Gewinn"]]
            .sum()
        )
        rows_dev = []
        for pl, grp in entwicklung.groupby("Product line"):
            grp = grp.sort_values("Jahr")
            if len(grp) >= 2:
                last = grp.iloc[-1]
                prev = grp.iloc[-2]
                u_curr, u_prev = float(last["Umsatz"]), float(prev["Umsatz"])
                g_curr, g_prev = float(last["Gewinn"]), float(prev["Gewinn"])
                u_pct = ((u_curr - u_prev) / u_prev * 100) if u_prev > 0 else float("nan")
                g_pct = ((g_curr - g_prev) / g_prev * 100) if g_prev > 0 else float("nan")
                letztes_jahr = int(last["Jahr"])
            else:
                u_curr = float(grp.iloc[-1]["Umsatz"])
                g_curr = float(grp.iloc[-1]["Gewinn"])
                u_pct = float("nan")
                g_pct = float("nan")
                letztes_jahr = int(grp.iloc[-1]["Jahr"])
            rows_dev.append({
                "Produktlinie": pl,
                "Letztes Jahr": letztes_jahr,
                "Umsatz": u_curr,
                "Gewinn": g_curr,
                "Umsatz Δ YoY %": u_pct,
                "Gewinn Δ YoY %": g_pct,
            })
        dev_df = pd.DataFrame(rows_dev).sort_values("Umsatz", ascending=False) if rows_dev else pd.DataFrame()

        with st.expander("Entwicklungstabelle nach Produktlinie (letztes Jahr vs. Vorjahr) & CSV-Export", expanded=True):
            if not dev_df.empty:
                rows_html = ""
                for _, r in dev_df.iterrows():
                    u_pct = r["Umsatz Δ YoY %"]
                    g_pct = r["Gewinn Δ YoY %"]
                    u_txt = f"{u_pct:+.1f} %" if pd.notna(u_pct) else "n/v"
                    g_txt = f"{g_pct:+.1f} %" if pd.notna(g_pct) else "n/v"
                    rows_html += (
                        "<tr>"
                        f"<td>{r['Produktlinie']}</td>"
                        f"<td class='num'>{int(r['Letztes Jahr'])}</td>"
                        f"<td class='num'>{r['Umsatz']:,.0f}</td>"
                        f"<td class='num'>{r['Gewinn']:,.0f}</td>"
                        f"<td class='num'>{u_txt}</td>"
                        f"<td class='num'>{g_txt}</td>"
                        "</tr>"
                    )
                table_html = f"""
                <div class="cockpit-table-wrap">
                  <table class="cockpit-table">
                    <thead>
                      <tr>
                        <th>Produktlinie</th>
                        <th class="num">Letztes Jahr</th>
                        <th class="num">Umsatz</th>
                        <th class="num">Gewinn</th>
                        <th class="num">Umsatz Δ YoY %</th>
                        <th class="num">Gewinn Δ YoY %</th>
                      </tr>
                    </thead>
                    <tbody>{rows_html}</tbody>
                  </table>
                </div>
                """
                st.markdown(table_html, unsafe_allow_html=True)
            csv_export = f_df.head(50000).to_csv(index=False).encode("utf-8")
            st.download_button(
                label="Gefilterte Auswahl herunterladen (CSV, bis zu 50.000 Zeilen)",
                data=csv_export,
                file_name="umsatz_gefiltert.csv",
                mime="text/csv",
            )
