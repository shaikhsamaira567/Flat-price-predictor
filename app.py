import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ---------------------------------------------------------
# Page configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="HomeValue | House Price Predictor",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

MODEL_PATH = Path(__file__).parent / "model.joblib"

# ---------------------------------------------------------
# Custom styling
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }
    .stApp {
        background:
          radial-gradient(circle at 90% 5%, rgba(32, 201, 151, .12), transparent 26%),
          linear-gradient(135deg, #071522 0%, #0b1e2d 52%, #102b3a 100%);
        color: #f4f8fb;
    }
    [data-testid="stHeader"] { background: rgba(0,0,0,0); }
    [data-testid="stToolbar"] { right: 1rem; }
    .block-container { padding-top: 2.2rem; padding-bottom: 3rem; max-width: 1180px; }
    .hero {
        padding: 2.1rem 2.2rem;
        border: 1px solid rgba(255,255,255,.12);
        border-radius: 24px;
        background: linear-gradient(120deg, rgba(20,48,66,.96), rgba(13,75,75,.82));
        box-shadow: 0 18px 55px rgba(0,0,0,.18);
        margin-bottom: 1.4rem;
    }
    .eyebrow {
        color: #69e2bd; font-size: .78rem; font-weight: 800;
        letter-spacing: .16em; text-transform: uppercase; margin-bottom: .65rem;
    }
    .hero h1 {
        font-family: 'Manrope', sans-serif; font-size: clamp(2rem, 4vw, 3.15rem);
        line-height: 1.1; letter-spacing: -.04em; color: #fff; margin: 0;
    }
    .hero p { color: #c3d5df; font-size: 1.02rem; margin: .8rem 0 0; max-width: 700px; }
    .section-title {
        color: #f5fbff; font-family: 'Manrope', sans-serif;
        font-size: 1.2rem; font-weight: 800; margin: .3rem 0 .2rem;
    }
    .section-subtitle { color: #a9bfcb; font-size: .9rem; margin-bottom: 1rem; }
    .panel {
        background: rgba(17, 39, 55, .88);
        border: 1px solid rgba(191,220,232,.13);
        border-radius: 20px; padding: 1.35rem 1.45rem;
        box-shadow: 0 12px 35px rgba(0,0,0,.12);
    }
    .result-card {
        background: linear-gradient(135deg, #123e48, #12645b);
        border: 1px solid rgba(113,242,201,.26);
        border-radius: 20px; padding: 1.55rem;
        min-height: 190px;
    }
    .result-label {
        color: #bcefe0; text-transform: uppercase; letter-spacing: .12em;
        font-size: .75rem; font-weight: 800;
    }
    .result-value {
        color: #fff; font-family: 'Manrope', sans-serif;
        font-size: clamp(2.1rem, 4vw, 3rem); font-weight: 800;
        letter-spacing: -.04em; margin: .55rem 0 .25rem;
    }
    .result-note { color: #c7eee3; font-size: .88rem; }
    .mini-card {
        background: rgba(255,255,255,.055);
        border: 1px solid rgba(255,255,255,.10);
        border-radius: 15px; padding: 1rem 1.1rem;
        height: 100%;
    }
    .mini-label { color: #9fb8c6; font-size: .78rem; margin-bottom: .35rem; }
    .mini-value { color: #f7fbfd; font-size: 1.15rem; font-weight: 800; }
    div[data-testid="stSlider"] label, div[data-testid="stNumberInput"] label {
        color: #dceaf0 !important; font-weight: 600 !important;
    }
    .stButton > button {
        width: 100%; border: 0; border-radius: 12px; padding: .78rem 1rem;
        color: #06251f; font-weight: 800; font-size: 1rem;
        background: linear-gradient(90deg, #68e5bf, #9af0d3);
        transition: transform .15s ease, filter .15s ease;
    }
    .stButton > button:hover { filter: brightness(1.05); transform: translateY(-1px); color: #06251f; }
    .stCaption, [data-testid="stCaptionContainer"] { color: #9fb6c3 !important; }
    .footer {
        color: #829ba9; font-size: .8rem; text-align: center;
        padding-top: 1.7rem; margin-top: 2rem;
        border-top: 1px solid rgba(255,255,255,.10);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Load the trained model
# ---------------------------------------------------------
@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


# ---------------------------------------------------------
# Header
# ---------------------------------------------------------
st.markdown(
    """
    <div class="hero">
      <div class="eyebrow">Smart property insights · Machine learning</div>
      <h1>Find your home's<br>estimated value.</h1>
      <p>Enter a property's area and number of bedrooms to get an estimated
      price from a trained Linear Regression model.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([1.05, 0.95], gap="large")

with left:
    st.markdown('<div class="section-title">01 / Property details</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">Adjust the details below to explore a price estimate.</div>', unsafe_allow_html=True)

    with st.container(border=True):
        area = st.slider(
            "Built-up area (sq. ft.)",
            min_value=650,
            max_value=1800,
            value=1200,
            step=10,
            help="Select the property's area in square feet.",
        )
        bedrooms = st.slider(
            "Number of bedrooms",
            min_value=1,
            max_value=4,
            value=2,
            step=1,
            help="Select the number of bedrooms.",
        )
        st.markdown(
            f"""
            <div class="mini-card">
              <div class="mini-label">Your property snapshot</div>
              <div class="mini-value">{area:,} sq. ft. &nbsp;·&nbsp; {bedrooms} bedroom{'s' if bedrooms != 1 else ''}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        predict_clicked = st.button("✨  Predict property price", type="primary")

with right:
    st.markdown('<div class="section-title">02 / Prediction</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">Your model-generated estimate will appear here.</div>', unsafe_allow_html=True)

    if predict_clicked:
        if not MODEL_PATH.exists():
            st.error(
                "The model file was not found. Add your dumped model named "
                "`model.joblib` in the same folder as `app.py`."
            )
        else:
            try:
                model = load_model()
                input_data = pd.DataFrame(
                    [[area, bedrooms]],
                    columns=["Area_sqft", "Bedrooms"],
                )
                prediction = float(model.predict(input_data)[0])

                if prediction <= 0:
                    st.warning(
                        "The model returned a non-positive estimate for these inputs. "
                        "Try another property configuration."
                    )
                else:
                    st.markdown(
                        f"""
                        <div class="result-card">
                          <div class="result-label">Estimated property price</div>
                          <div class="result-value">₹ {prediction:,.2f} Lakhs</div>
                          <div class="result-note">Based on the area and bedroom details entered.</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    st.write("")
                    c1, c2 = st.columns(2)
                    with c1:
                        st.markdown(
                            f'<div class="mini-card"><div class="mini-label">Area</div><div class="mini-value">{area:,} sq. ft.</div></div>',
                            unsafe_allow_html=True,
                        )
                    with c2:
                        st.markdown(
                            f'<div class="mini-card"><div class="mini-label">Bedrooms</div><div class="mini-value">{bedrooms}</div></div>',
                            unsafe_allow_html=True,
                        )
                    st.caption("This is a model estimate, not a formal property valuation.")
            except Exception as exc:
                st.error(f"Could not generate the prediction: {exc}")
                st.info(
                    "Please check that `model.joblib` is the model trained with "
                    "`Area_sqft` and `Bedrooms` as input features, and that the "
                    "scikit-learn version is compatible."
                )
    else:
        st.markdown(
            """
            <div class="panel" style="min-height:190px;display:flex;flex-direction:column;justify-content:center;">
              <div style="font-size:2rem;margin-bottom:.6rem;">🏡</div>
              <div style="font-size:1.05rem;font-weight:800;color:#f5fbff;">Ready when you are</div>
              <div style="color:#a9bfcb;font-size:.9rem;margin-top:.4rem;">
                Choose the property details and select the prediction button.
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.write("")
st.markdown('<div class="section-title">How it works</div>', unsafe_allow_html=True)
st.markdown('<div class="section-subtitle">A simple interface powered by your trained machine learning model.</div>', unsafe_allow_html=True)
step1, step2, step3 = st.columns(3, gap="medium")
for col, number, heading, detail in [
    (step1, "01", "Enter details", "Provide the area in sq. ft. and number of bedrooms."),
    (step2, "02", "Run the model", "The saved Linear Regression model processes your inputs."),
    (step3, "03", "View estimate", "See the predicted property price in lakhs."),
]:
    with col:
        st.markdown(
            f"""
            <div class="mini-card">
              <div style="color:#69e2bd;font-weight:800;font-size:.78rem;letter-spacing:.12em;">STEP {number}</div>
              <div style="color:#f5fbff;font-weight:800;margin:.45rem 0;">{heading}</div>
              <div style="color:#a9bfcb;font-size:.87rem;">{detail}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown(
    """
    <div class="footer">
      Built with Streamlit · Powered by Linear Regression<br>
      For educational and demonstration purposes.
    </div>
    """,
    unsafe_allow_html=True,
)
