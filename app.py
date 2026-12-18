from pathlib import Path
import html
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(
    page_title="Retail Demand Forecasting",
    page_icon="📈",
    layout="wide"
)


st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #F4F7FB;
    color: #172B4D;
    font-family: 'Segoe UI', sans-serif;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10243A 0%, #173B50 100%);
    border-right: 1px solid #24465A;
}

[data-testid="stSidebar"] * {
    color: #F4F8FC;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF;
    font-weight: 700;
}

[data-testid="stSidebar"] label {
    color: #D7E5EF !important;
    font-weight: 600;
}

/* Sidebar select boxes */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border: 1px solid #DCE5ED;
    border-radius: 10px;
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #17324D !important;
}

/* Main headings */
h1, h2, h3 {
    color: #17324D !important;
    font-weight: 700 !important;
}

h2 {
    font-size: 1.45rem !important;
}

h3 {
    font-size: 1.1rem !important;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #102A43 0%, #174A62 65%, #087E83 100%);
    padding: 32px 36px;
    border-radius: 18px;
    margin-bottom: 28px;
    box-shadow: 0 8px 24px rgba(16, 42, 67, 0.13);
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 2.25rem !important;
    margin: 0 0 8px 0;
    letter-spacing: -0.8px;
}

.hero p {
    color: #D9EAF1;
    font-size: 1rem;
    margin: 0;
}

/* KPI cards */
.kpi-card {
    background: #FFFFFF;
    padding: 23px 24px;
    border-radius: 15px;
    border: 1px solid #E5ECF2;
    border-left: 5px solid #159A9C;
    box-shadow: 0 5px 18px rgba(20, 45, 70, 0.055);
    min-height: 125px;
}

.kpi-label {
    color: #66788A;
    font-size: 0.88rem;
    font-weight: 600;
    margin-bottom: 13px;
}

.kpi-value {
    color: #17324D;
    font-size: 1.85rem;
    font-weight: 750;
    line-height: 1.2;
    overflow-wrap: anywhere;
}

.kpi-subtitle {
    color: #159A9C;
    font-size: 0.78rem;
    margin-top: 8px;
}

/* Section headings */
.section-heading {
    color: #17324D;
    font-size: 1.3rem;
    font-weight: 700;
    margin-top: 30px;
    margin-bottom: 15px;
}

/* Information panels */
.info-panel {
    background: #FFFFFF;
    border: 1px solid #E5ECF2;
    border-radius: 15px;
    padding: 23px 25px;
    box-shadow: 0 5px 18px rgba(20, 45, 70, 0.045);
    line-height: 1.8;
    color: #40566B;
}

.info-panel strong {
    color: #17324D;
}

.info-highlight {
    color: #087E83;
    font-weight: 700;
}

/* Charts */
[data-testid="stLineChart"] {
    background: #FFFFFF;
    padding: 15px;
    border: 1px solid #E5ECF2;
    border-radius: 15px;
    box-shadow: 0 5px 18px rgba(20, 45, 70, 0.045);
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #E5ECF2;
    border-radius: 12px;
    overflow: hidden;
}

/* Expanders */
[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #E2EAF1;
    border-radius: 12px;
}

/* Sidebar caption */
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #B9CFDC;
}

/* Footer */
.footer {
    text-align: center;
    color: #8192A3;
    font-size: 0.82rem;
    padding-top: 30px;
    padding-bottom: 10px;
}

/* Responsive adjustments */
@media (max-width: 768px) {
    .hero {
        padding: 24px;
    }

    .hero h1 {
        font-size: 1.7rem !important;
    }

    .kpi-value {
        font-size: 1.4rem;
    }
}

</style>
""", unsafe_allow_html=True)



BASE_DIR = Path(__file__).resolve().parent

FORECAST_FILE = BASE_DIR / "all_item_store_forecasts.csv.gz"
INVENTORY_FILE = BASE_DIR / "all_item_store_inventory_scenarios.csv"
MODEL_FILE = BASE_DIR / "model_comparison.csv"



@st.cache_data
def load_data():
    forecasts = pd.read_csv(FORECAST_FILE, parse_dates=["date"])
    inventory = pd.read_csv(INVENTORY_FILE)
    comparison = (
        pd.read_csv(MODEL_FILE)
        if MODEL_FILE.exists()
        else pd.DataFrame()
    )
    return forecasts, inventory, comparison


try:
    forecasts, inventory, comparison = load_data()

except FileNotFoundError as exc:
    st.error(
        f"Required file not found: {exc}. "
        "Run the full-catalogue notebook cells first."
    )
    st.stop()



with st.sidebar:

    st.markdown("""
    <div style="padding: 12px 0 24px 0;">
        <div style="font-size: 2rem;">📈</div>
        <div style="font-size: 1.35rem; font-weight: 750; color: white;">
            RETAIL ANALYTICS
        </div>
        <div style="font-size: 0.78rem; color: #B9CFDC;">
            Demand Forecasting Platform
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Forecast selection")

    categories = (
        ["All"] +
        sorted(forecasts["cat_id"].dropna().unique().tolist())
    )

    category = st.selectbox(
        "Product category",
        categories
    )

    available = (
        forecasts
        if category == "All"
        else forecasts[forecasts["cat_id"] == category]
    )

    store_options = (
        ["All"] +
        sorted(available["store_id"].dropna().unique().tolist())
    )

    store = st.selectbox(
        "Store",
        store_options
    )

    if store != "All":
        available = available[
            available["store_id"] == store
        ]

    series_options = sorted(
        (
            available["item_id"] + " | " +
            available["store_id"]
        ).unique().tolist()
    )

    if not series_options:
        st.warning(
            "No item-store series available for this selection."
        )
        st.stop()

    selected_series = st.selectbox(
        "Item and store",
        series_options
    )

    st.markdown("---")

    st.markdown("""
    <div style="
        background: rgba(255,255,255,0.08);
        padding: 15px;
        border-radius: 12px;
        margin-top: 12px;
    ">
        <div style="font-size: 0.78rem; color: #B9CFDC;">
            FORECAST HORIZON
        </div>
        <div style="font-size: 1.5rem; color: white; font-weight: 700;">
            28 Days
        </div>
        <div style="font-size: 0.78rem; color: #B9CFDC;">
            Full M5 catalogue
        </div>
    </div>
    """, unsafe_allow_html=True)



item_id, store_id = selected_series.split(" | ", 1)

selected = forecasts[
    (forecasts["item_id"] == item_id) &
    (forecasts["store_id"] == store_id)
].sort_values("date")

stock = inventory[
    (inventory["item_id"] == item_id) &
    (inventory["store_id"] == store_id)
]


st.markdown("""
<div class="hero">
    <h1>Retail Demand Forecasting</h1>
    <p>
        Intelligent demand insights and inventory planning
        across the complete M5 retail catalogue.
    </p>
</div>
""", unsafe_allow_html=True)


st.markdown(
    f"""
    <div style="margin-bottom: 18px;">
        <div style="
            color: #718397;
            font-size: 0.82rem;
            font-weight: 650;
            letter-spacing: 1px;
            text-transform: uppercase;
        ">
            CURRENT SELECTION
        </div>
        <div style="
            color: #17324D;
            font-size: 1.65rem;
            font-weight: 750;
            margin-top: 5px;
        ">
            {html.escape(item_id)} <span style="color:#159A9C;">—</span>
            {html.escape(store_id)}
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


model_used = (
    selected["model_used"].iloc[0]
    if not selected.empty
    else "Not available"
)

total_demand = selected["predicted_demand"].sum()

if not stock.empty:
    stock_quantity = int(
        stock["suggested_stock_quantity"].iloc[0]
    )
    stock_display = f"{stock_quantity:,}"
else:
    stock_display = "N/A"


c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">28-DAY FORECAST DEMAND</div>
        <div class="kpi-value">{total_demand:,.1f}</div>
        <div class="kpi-subtitle">Total predicted units</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">FORECASTING METHOD</div>
        <div class="kpi-value" style="font-size:1.35rem;">
            {html.escape(str(model_used))}
        </div>
        <div class="kpi-subtitle">Selected forecast model</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">ILLUSTRATIVE LEAD-TIME STOCK</div>
        <div class="kpi-value">{stock_display}</div>
        <div class="kpi-subtitle">Suggested stock quantity</div>
    </div>
    """, unsafe_allow_html=True)


st.markdown(
    '<div class="section-heading">📊 Daily Demand Forecast</div>',
    unsafe_allow_html=True
)

st.caption(
    "Predicted daily unit demand over the next 28 days."
)




forecast_fig = go.Figure()

forecast_fig.add_trace(
    go.Scatter(
        x=selected["date"],
        y=selected["predicted_demand"],
        mode="lines+markers",
        name="Forecast Demand",

        
        line=dict(
            color="#087E83",
            width=3.5,
            shape="linear"
        ),

        
        marker=dict(
            size=7,
            color="#087E83",
            line=dict(
                color="#FFFFFF",
                width=1.5
            )
        ),

        
        fill="tozeroy",
        fillcolor="rgba(8, 126, 131, 0.10)",

        
        hovertemplate=(
            "<b>%{x|%A, %d %b %Y}</b><br>"
            "Forecast Demand: <b>%{y:,.1f}</b> units"
            "<extra></extra>"
        )
    )
)


forecast_fig.update_layout(
    height=430,
    autosize=True,

    
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",

    
    margin=dict(
        l=20,
        r=25,
        t=25,
        b=20
    ),

    
    hovermode="x unified",
    showlegend=False,

    
    font=dict(
        family="Segoe UI, sans-serif",
        color="#40566B",
        size=12
    ),

    
    xaxis=dict(
        title=None,
        showgrid=False,
        showline=True,
        linecolor="#DCE5ED",
        tickformat="%d %b",
        tickfont=dict(
            size=11,
            color="#718397"
        ),
        fixedrange=False
    ),

    
    yaxis=dict(
        title=dict(
            text="Predicted Units",
            font=dict(
                size=12,
                color="#718397"
            )
        ),
        rangemode="tozero",
        showgrid=True,
        gridcolor="#E9EFF4",
        griddash="dash",
        zeroline=False,
        tickfont=dict(
            size=11,
            color="#718397"
        ),
        fixedrange=False
    ),

    
    hoverlabel=dict(
        bgcolor="#17324D",
        bordercolor="#17324D",
        font=dict(
            color="#FFFFFF",
            size=12
        )
    )
)


st.plotly_chart(
    forecast_fig,
    use_container_width=True,
    config={
        "displayModeBar": True,
        "scrollZoom": True,
        "responsive": True,
        "doubleClick": "reset"
    }
)


with st.expander("View daily forecast data"):

    st.dataframe(
        selected[
            ["date", "predicted_demand", "model_used"]
        ],
        use_container_width=True,
        hide_index=True
    )






if not comparison.empty:

    st.markdown(
        '<div class="section-heading">🧠 Model Performance Analysis</div>',
        unsafe_allow_html=True
    )

    with st.expander(
        "Explore representative-sample model comparison",
        expanded=False
    ):

        st.caption(
            "Performance comparison from the representative validation sample."
        )

        st.dataframe(
            comparison,
            use_container_width=True,
            hide_index=True
        )



with st.expander("About the forecasting methodology"):

    st.write(
        "Full-catalogue forecasts use a Seasonal Naive baseline. "
        "The latest seven observed sales values are repeated over "
        "the forecast horizon."
    )

    st.write(
        "Detailed SARIMA, Prophet (if installed), machine-learning "
        "and hybrid model comparisons are reported separately for "
        "the representative validation sample."
    )

    st.write(
        "Inventory quantities are illustrative because the M5 dataset "
        "does not contain actual stock levels or supplier lead times."
    )



st.markdown("""
<div class="footer">
    RETAIL DEMAND FORECASTING PLATFORM
    <br>
    M5 Dataset | 28-Day Forecast Horizon | Research Prototype
</div>
""", unsafe_allow_html=True)