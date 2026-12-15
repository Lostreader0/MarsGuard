
import streamlit as st
import tensorflow as tf
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import json
import base64
import hashlib

from pathlib import Path
from PIL import Image, ImageOps

# ==================================================
# CONFIGURATION
# ==================================================

BASE = Path(__file__).resolve().parent

st.set_page_config(
    page_title="MarsGuard | Terrain Intelligence",
    page_icon=":material/public:",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================================================
# COLOR PALETTE
# ==================================================

COLORS = [
    "#03071E",
    "#370617",
    "#6A040F",
    "#9D0208",
    "#D00000",
    "#DC2F02",
    "#E85D04",
    "#F48C06",
    "#FAA307",
    "#FFBA08"
]

# ==================================================
# HTML RENDERING
# ==================================================

def render_html(content):
    cleaned = "".join(
        line.strip()
        for line in content.splitlines()
    )
    st.markdown(cleaned, unsafe_allow_html=True)


# ==================================================
# BACKGROUND IMAGE
# ==================================================

def get_background():
    path = BASE / "assets" / "mars_rover.png"

    if path.exists():
        return base64.b64encode(
            path.read_bytes()
        ).decode("utf-8")

    return ""


background = get_background()

# ==================================================
# COMPLETE STYLESHEET
# ==================================================

render_html(f"""
<style>

.stApp {{
    background:
        linear-gradient(
            135deg,
            rgba(55,6,23,0.48),
            rgba(106,4,15,0.28),
            rgba(3,7,30,0.68)
        ),
        url("data:image/png;base64,{background}");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}

.block-container {{
    max-width: 1450px;
    padding: 2rem 3rem;
}}

header[data-testid="stHeader"] {{
    background: transparent;
}}

#MainMenu, footer {{
    visibility: hidden;
}}

h1, h2, h3 {{
    color: #FFF4E6 !important;
    letter-spacing: -0.6px;
}}

/* BRAND HEADER */

.brand-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px 0 25px;
}}

.brand-name {{
    font-size: 25px;
    font-weight: 900;
    letter-spacing: 5px;
    color: #FFBA08;
}}

.brand-tag {{
    color: #FFF4E6;
    font-size: 11px;
    letter-spacing: 3px;
}}

/* HERO */

.hero {{
    min-height: 510px;
    padding: 55px;
    display: flex;
    flex-direction: column;
    justify-content: center;

    background:
        linear-gradient(
            90deg,
            rgba(3,7,30,0.87),
            rgba(55,6,23,0.42) 42%,
            rgba(55,6,23,0.03) 85%
        ),
        url("data:image/png;base64,{background}");

    background-size: cover;
    background-position: center;
    border: 1px solid #F48C06;
    border-radius: 22px;
    margin-bottom: 25px;
    box-shadow: 0 20px 60px #03071E50;
}}

.eyebrow {{
    color: #FFBA08;
    font-size: 12px;
    letter-spacing: 3px;
    font-weight: 700;
}}

.hero-title {{
    font-size: clamp(38px, 5vw, 76px);
    font-weight: 850;
    line-height: 1.05;
    color: #FFFFFF;
    max-width: 650px;
    margin: 20px 0;
    letter-spacing: -2px;
}}

.hero-highlight {{
    color: #FFBA08;
}}

.hero-description {{
    color: #FFF4E6;
    max-width: 480px;
    font-size: 17px;
    line-height: 1.7;
}}

.hero-tag {{
    display: inline-block;
    padding: 9px 15px;
    margin-top: 24px;
    margin-right: 8px;
    border: 1px solid #F48C06;
    border-radius: 30px;
    background: #37061790;
    color: #FFBA08;
    font-size: 11px;
    letter-spacing: 2px;
}}

/* STATISTICS */

.stat-card {{
    background: linear-gradient(
        135deg,
        #9D0208,
        #DC2F02,
        #E85D04
    );

    border: 1px solid #F48C06;
    border-radius: 15px;
    padding: 25px;
    min-height: 135px;
    box-shadow: 0 8px 25px #37061750;
    transition: 0.3s ease;
}}

.stat-card:hover {{
    transform: translateY(-5px);
    box-shadow: 0 10px 35px #E85D0450;
}}

.stat-value {{
    font-size: 42px;
    font-weight: 850;
    color: #FFFFFF;
}}

.stat-label {{
    color: #FFF4E6;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 1.5px;
    margin-top: 8px;
}}

/* SECTION HEADERS */

.section-label {{
    background: linear-gradient(
        90deg,
        #DC2F02,
        #9D0208,
        rgba(55,6,23,0.40)
    );

    border-left: 5px solid #FFBA08;
    color: #FFFFFF;
    padding: 14px 20px;
    border-radius: 6px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 3px;
    margin-top: 35px;
    margin-bottom: 15px;
}}

/* TERRAIN CARDS */

.terrain-card {{
    background: linear-gradient(
        145deg,
        rgba(106,4,15,0.92),
        rgba(55,6,23,0.94)
    );

    border: 1px solid #E85D04;
    border-radius: 14px;
    padding: 20px;
    min-height: 150px;
    backdrop-filter: blur(12px);
    transition: 0.3s ease;
}}

.terrain-card:hover {{
    transform: translateY(-5px);
    border-color: #FFBA08;
    box-shadow: 0 8px 30px #F48C0640;
}}

.terrain-name {{
    color: #FFBA08;
    font-size: 22px;
    font-weight: 750;
}}

.terrain-description {{
    color: #FFF4E6;
    font-size: 14px;
    line-height: 1.6;
    margin-top: 10px;
}}

.terrain-index {{
    color: #F48C06;
    font-size: 11px;
    letter-spacing: 2px;
    margin-bottom: 10px;
}}

/* UPLOAD */

[data-testid="stFileUploaderDropzone"] {{
    background: rgba(55,6,23,0.88);
    border: 2px dashed #F48C06;
    border-radius: 14px;
    padding: 25px;
}}

/* BUTTONS */

.stButton > button {{
    background: linear-gradient(
        100deg,
        #E85D04,
        #F48C06,
        #FFBA08
    );

    color: #03071E;
    border: none;
    border-radius: 10px;
    font-weight: 800;
    min-height: 52px;
    width: 100%;
    transition: 0.25s ease;
}}

.stButton > button:hover {{
    background: #FFBA08;
    color: #03071E;
    transform: translateY(-2px);
    box-shadow: 0 0 25px #FAA30760;
}}

.stButton > button:disabled {{
    background: #6A040F;
    color: #D9B6A8;
    transform: none;
    box-shadow: none;
}}

/* RESULTS */

.waiting-card {{
    background: rgba(55,6,23,0.85);
    border: 1px dashed #F48C06;
    border-radius: 14px;
    padding: 65px 20px;
    min-height: 260px;
    text-align: center;
    color: #FFD8A8;
}}

.scan-icon {{
    font-size: 65px;
    color: #FFBA08;
    animation: pulse 2s infinite;
}}

@keyframes pulse {{
    0%, 100% {{ opacity: 1; }}
    50% {{ opacity: 0.35; }}
}}

.result-card {{
    background: linear-gradient(
        135deg,
        #6A040F,
        #9D0208,
        #DC2F02
    );

    border: 1px solid #FFBA08;
    border-radius: 14px;
    padding: 25px;
    margin-bottom: 20px;
}}

.result-name {{
    font-size: 42px;
    font-weight: 850;
    color: #FFBA08;
}}

/* METRICS */

[data-testid="stMetric"] {{
    background: rgba(55,6,23,0.88);
    border: 1px solid #9D0208;
    border-radius: 12px;
    padding: 20px;
}}

[data-testid="stMetricValue"] {{
    color: #FFBA08;
}}

/* TABS */

[data-baseweb="tab-list"] {{
    background: rgba(55,6,23,0.90);
    border: 1px solid #9D0208;
    padding: 8px;
    border-radius: 12px;
    gap: 8px;
}}

[data-baseweb="tab"] {{
    color: #FFF4E6;
    font-weight: 600;
}}

[data-baseweb="tab"][aria-selected="true"] {{
    background: #E85D04;
    color: #FFFFFF;
    border-radius: 8px;
}}

/* IMAGES */

[data-testid="stImage"] img {{
    border-radius: 12px;
    border: 1px solid #F48C06;
}}

/* NETWORK DIAGRAM */

.network-panel {{
    background: linear-gradient(
        135deg,
        rgba(3,7,30,0.97),
        rgba(55,6,23,0.95)
    );

    border: 1px solid #E85D04;
    border-radius: 18px;
    padding: 20px;
    margin: 20px 0;
}}

.network-panel svg {{
    width: 100%;
    height: auto;
}}

/* PROCESS CARDS */

.process-card {{
    background: rgba(55,6,23,0.92);
    border: 1px solid #E85D04;
    border-top: 4px solid #FFBA08;
    border-radius: 12px;
    padding: 20px;
    min-height: 170px;
}}

.process-number {{
    font-size: 32px;
    color: #F48C06;
    font-weight: 850;
}}

.process-title {{
    color: #FFBA08;
    font-size: 19px;
    font-weight: 700;
    margin: 8px 0;
}}

.process-text {{
    color: #FFF4E6;
    font-size: 14px;
    line-height: 1.5;
}}

/* DIVIDERS */

hr {{
    border-color: #E85D04 !important;
    opacity: 0.5;
}}

/* FOOTER */

.footer-panel {{
    text-align: center;
    background: rgba(3,7,30,0.90);
    border-top: 2px solid #E85D04;
    border-radius: 12px;
    padding: 35px;
    margin-top: 35px;
}}

.footer-brand {{
    color: #FFBA08;
    font-size: 24px;
    font-weight: 850;
    letter-spacing: 5px;
}}

/* MOBILE */

@media (max-width: 768px) {{

    .block-container {{
        padding: 1rem;
    }}

    .hero {{
        min-height: 400px;
        padding: 25px;
        background-position: 65% center;
    }}

    .hero-title {{
        font-size: 40px;
    }}

    .stat-value {{
        font-size: 30px;
    }}

    .terrain-card {{
        min-height: 130px;
    }}

    .brand-tag {{
        display: none;
    }}

}}

</style>
""")

# ==================================================
# LOAD MODEL
# ==================================================

@st.cache_resource
def load_model():

    return tf.keras.models.load_model(
        BASE / "marsguard.keras",
        compile=False
    )


model = load_model()

with open(
    BASE / "class_names.json",
    encoding="utf-8"
) as f:

    class_names = json.load(f)

# ==================================================
# TERRAIN INFORMATION
# ==================================================

terrain_info = {

    "soil": {
        "name": "Soil",
        "description":
            "Fine-grained material covering "
            "the Martian surface.",
        "color": "#FFBA08"
    },

    "bedrock": {
        "name": "Bedrock",
        "description":
            "Exposed, consolidated geological "
            "rock formations.",
        "color": "#F48C06"
    },

    "sand": {
        "name": "Sand",
        "description":
            "Loose granular deposits and "
            "wind-shaped surface textures.",
        "color": "#E85D04"
    },

    "big_rock": {
        "name": "Big Rock",
        "description":
            "Large individual rocks and "
            "potential surface obstacles.",
        "color": "#D00000"
    }

}

# ==================================================
# REUSABLE COMPONENTS
# ==================================================

def section(number, title):

    render_html(f"""
    <div class="section-label">
        {number} / {title}
    </div>
    """)


def stat_card(value, label):

    render_html(f"""
    <div class="stat-card">
        <div class="stat-value">{value}</div>
        <div class="stat-label">{label}</div>
    </div>
    """)


def process_card(number, title, description):

    render_html(f"""
    <div class="process-card">

        <div class="process-number">
            {number}
        </div>

        <div class="process-title">
            {title}
        </div>

        <div class="process-text">
            {description}
        </div>

    </div>
    """)


def style_chart(fig, height=350):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(55,6,23,0.55)",
        font=dict(
            color="#FFF4E6",
            size=13
        ),
        height=height,
        margin=dict(
            l=40,
            r=25,
            t=35,
            b=40
        )
    )

    return fig


# ==================================================
# CNN ARCHITECTURE VISUALIZATION
# ==================================================

def create_architecture():

    parts = ["""
    <svg xmlns="http://www.w3.org/2000/svg"
         viewBox="0 0 1200 440"
         font-family="Arial, sans-serif">

    <defs>

        <linearGradient id="front"
            x1="0" y1="0" x2="1" y2="1">

            <stop offset="0%" stop-color="#F48C06"/>
            <stop offset="100%" stop-color="#9D0208"/>

        </linearGradient>

        <linearGradient id="top"
            x1="0" y1="0" x2="1" y2="1">

            <stop offset="0%" stop-color="#FFBA08"/>
            <stop offset="100%" stop-color="#E85D04"/>

        </linearGradient>

        <marker id="arrow"
            markerWidth="8"
            markerHeight="8"
            refX="7"
            refY="4"
            orient="auto">

            <path d="M0 0 L8 4 L0 8 Z"
                  fill="#FAA307"/>

        </marker>

    </defs>

    <text x="35" y="35"
          fill="#FFBA08"
          font-size="15"
          font-weight="bold"
          letter-spacing="3">
        MARSGUARD / CALIBRATED V2
    </text>

    <text x="35" y="65"
          fill="#FFFFFF"
          font-size="23"
          font-weight="bold">
        Terrain Feature Extraction
    </text>
    """]

    layers = [

        (35, 130, 110, 150, 3,
         "INPUT", "128 x 128 x 3"),

        (210, 145, 85, 120, 5,
         "BLOCK 01", "64 x 64 x 32"),

        (370, 160, 65, 90, 6,
         "BLOCK 02", "32 x 32 x 64"),

        (515, 175, 45, 60, 7,
         "BLOCK 03", "16 x 16 x 128"),

        (650, 185, 28, 40, 8,
         "BLOCK 04", "8 x 8 x 256")

    ]

    for i, layer in enumerate(layers):

        x, y, w, h, depth, label, dims = layer

        for j in reversed(range(depth)):

            dx = x + j * 6
            dy = y - j * 4

            parts.append(f"""
            <g transform="translate({dx},{dy})">

                <polygon
                    points="0,0 {w},0
                            {w+13},-12 13,-12"
                    fill="url(#top)"
                    stroke="#FFBA08"/>

                <polygon
                    points="{w},0 {w+13},-12
                            {w+13},{h-12} {w},{h}"
                    fill="#6A040F"
                    stroke="#F48C06"/>

                <rect width="{w}" height="{h}"
                    fill="url(#front)"
                    stroke="#FFBA08"
                    rx="2"/>

            </g>
            """)

            if j == 0:

                for k in range(1, 5):

                    parts.append(f"""
                    <line
                        x1="{dx+w*k/5}"
                        y1="{dy}"
                        x2="{dx+w*k/5}"
                        y2="{dy+h}"
                        stroke="#FFBA08"
                        opacity="0.25"/>

                    <line
                        x1="{dx}"
                        y1="{dy+h*k/5}"
                        x2="{dx+w}"
                        y2="{dy+h*k/5}"
                        stroke="#FFBA08"
                        opacity="0.25"/>
                    """)

        parts.append(f"""
        <text x="{x+w/2}" y="320"
              text-anchor="middle"
              fill="#FFBA08"
              font-size="13"
              font-weight="bold">
            {label}
        </text>

        <text x="{x+w/2}" y="342"
              text-anchor="middle"
              fill="#FFFFFF"
              font-size="12">
            {dims}
        </text>
        """)

        if i < len(layers) - 1:

            next_x = layers[i+1][0]

            parts.append(f"""
            <line
                x1="{x+w+depth*6+12}"
                y1="205"
                x2="{next_x-12}"
                y2="205"
                stroke="#FAA307"
                stroke-width="2"
                marker-end="url(#arrow)"/>
            """)

    # Global Average Pooling

    parts.append("""
    <line x1="735" y1="205"
          x2="775" y2="205"
          stroke="#FAA307"
          stroke-width="2"
          marker-end="url(#arrow)"/>

    <rect x="785" y="150"
          width="22" height="110"
          rx="5"
          fill="#DC2F02"
          stroke="#FFBA08"/>

    <text x="796" y="320"
          text-anchor="middle"
          fill="#FFBA08"
          font-size="13"
          font-weight="bold">
        GAP
    </text>

    <text x="796" y="342"
          text-anchor="middle"
          fill="#FFFFFF"
          font-size="12">
        256
    </text>
    """)

    # Dense and output layers

    dense_nodes = [130, 165, 200, 235, 270]
    output_nodes = [145, 185, 225, 265]

    for y in dense_nodes:

        parts.append(f"""
        <line x1="807" y1="205"
              x2="900" y2="{y}"
              stroke="#E85D04"
              opacity="0.55"/>
        """)

        for oy in output_nodes:

            parts.append(f"""
            <line x1="900" y1="{y}"
                  x2="1015" y2="{oy}"
                  stroke="#F48C06"
                  opacity="0.25"/>
            """)

    for y in dense_nodes:

        parts.append(f"""
        <circle cx="900" cy="{y}"
                r="11"
                fill="#E85D04"
                stroke="#FFBA08"
                stroke-width="2"/>
        """)

    names = [
        "Soil",
        "Bedrock",
        "Sand",
        "Big Rock"
    ]

    colors = [
        "#FFBA08",
        "#F48C06",
        "#E85D04",
        "#D00000"
    ]

    for y, name, color in zip(
        output_nodes, names, colors
    ):

        parts.append(f"""
        <circle cx="1015" cy="{y}"
                r="12"
                fill="{color}"
                stroke="#FFBA08"
                stroke-width="2"/>

        <text x="1040" y="{y+5}"
              fill="#FFFFFF"
              font-size="14">
            {name}
        </text>
        """)

    parts.append("""
    <text x="900" y="320"
          text-anchor="middle"
          fill="#FFBA08"
          font-size="13"
          font-weight="bold">
        DENSE
    </text>

    <text x="900" y="342"
          text-anchor="middle"
          fill="#FFFFFF"
          font-size="12">
        128 + Dropout
    </text>

    <text x="1050" y="320"
          text-anchor="middle"
          fill="#FFBA08"
          font-size="13"
          font-weight="bold">
        SOFTMAX
    </text>

    <text x="1050" y="342"
          text-anchor="middle"
          fill="#FFFFFF"
          font-size="12">
        4 Classes
    </text>

    <rect x="35" y="380"
          width="1130" height="42"
          rx="8"
          fill="#370617"
          stroke="#9D0208"/>

    <text x="600" y="406"
          text-anchor="middle"
          fill="#FFBA08"
          font-size="13">

        CONVOLUTION + BATCH NORMALIZATION
        + MAX POOLING + FEATURE CLASSIFICATION

    </text>

    </svg>
    """)

    return "".join(parts)


# ==================================================
# BRAND HEADER
# ==================================================

render_html("""
<div class="brand-bar">

    <div class="brand-name">
        MARSGUARD
    </div>

    <div class="brand-tag">
        PLANETARY TERRAIN INTELLIGENCE
    </div>

</div>
""")

# ==================================================
# HERO BANNER
# ==================================================

render_html("""
<div class="hero">

    <div class="eyebrow">
        DEEP LEARNING / PLANETARY EXPLORATION
    </div>

    <div class="hero-title">
        Explore Mars.<br>
        Decode Its<br>
        <span class="hero-highlight">
            Terrain.
        </span>
    </div>

    <div class="hero-description">
        Discover the Red Planet through artificial intelligence. MarsGuard identifies Martian
        terrain using a custom convolutional neural
        network trained on real NASA rover imagery.
    </div>

    <div>
        <span class="hero-tag">NASA AI4MARS</span>
        <span class="hero-tag">CALIBRATED V2</span>
        <span class="hero-tag">DEEP LEARNING</span>
    </div>

</div>
""")

# ==================================================
# KEY STATISTICS
# ==================================================

cols = st.columns(4)

stats = [

    ("84.5%", "TEST ACCURACY"),

    ("4,000", "TERRAIN PATCHES"),

    ("04", "TERRAIN CLASSES"),

    ("0.85", "MACRO F1-SCORE")

]

for col, (value, label) in zip(cols, stats):

    with col:

        stat_card(value, label)

# ==================================================
# SESSION STATE
# ==================================================

if "prediction" not in st.session_state or (st.session_state.prediction is not None and not isinstance(st.session_state.prediction, dict)):
    st.session_state.prediction = None

if "image_key" not in st.session_state:
    st.session_state.image_key = None

# ==================================================
# TERRAIN ANALYSIS
# ==================================================

section("01", "TERRAIN ANALYSIS")

st.header("Analyze the Martian Surface")

st.caption(
    "Upload a terrain patch or full rover photograph, or explore "
    "held-out NASA test samples."
)

left, right = st.columns(
    [1, 1],
    gap="large"
)

image = None
sample_label = None

with left:

    st.subheader("Image Input")

    source = st.radio(
        "Choose image source",
        ["Upload Image", "NASA Sample"],
        horizontal=True
    )

    if source == "Upload Image":

        uploaded = st.file_uploader(
            "Upload a Martian terrain image",
            type=["jpg", "jpeg", "png"]
        )

        if uploaded is not None:

            try:

                image = Image.open(
                    uploaded
                ).convert("RGB")

            except Exception:

                st.error(
                    "Unable to open the selected image."
                )

    else:

        selected_class = st.selectbox(
            "Terrain category",
            class_names,
            format_func=lambda x:
                terrain_info[x]["name"]
        )

        samples = sorted(
            (BASE / "sample_images").glob(
                f"{selected_class}_*.jpg"
            )
        )

        if samples:

            selected_sample = st.selectbox(
                "Select a test sample",
                samples,
                format_func=lambda p: p.stem
            )

            image = Image.open(
                selected_sample
            ).convert("RGB")

            sample_label = selected_class

        else:

            st.warning(
                "No sample images were found."
            )

    # Reset old predictions when image changes

    if image is not None:

        current_key = hashlib.sha256(
            image.tobytes()
            + str(image.size).encode()
        ).hexdigest()

    else:

        current_key = None

    if current_key != st.session_state.image_key:

        st.session_state.prediction = None

        st.session_state.image_key = current_key

    if image is not None:

        st.image(
            image,
            caption="Selected Martian terrain",
            width=320
        )

        st.caption(
            f"Original resolution: "
            f"{image.width} x {image.height}"
        )

    classify = st.button(
        "RUN TERRAIN ANALYSIS",
        disabled=image is None
    )

# ==================================================
# CNN PREDICTION
# ==================================================

if classify and image is not None:

    with st.spinner("Analyzing Martian terrain..."):

        # Preserve native patch scale for full rover photographs.
        processed = ImageOps.grayscale(image).convert("RGB")
        w, h = processed.size
        if min(w, h) < 128:
            scale = 128 / min(w, h)
            processed = processed.resize((round(w * scale), round(h * scale)), Image.Resampling.BILINEAR)
        w, h = processed.size
        # Bound inference cost for unusually large uploads.
        if max(w, h) > 2048:
            processed.thumbnail((2048, 2048), Image.Resampling.BILINEAR)
        w, h = processed.size
        nx, ny = max(1, round(w / 128)), max(1, round(h / 128))
        xs = np.linspace(0, w, nx + 1, dtype=int)
        ys = np.linspace(0, h, ny + 1, dtype=int)
        patches = []
        for row in range(ny):
            for col in range(nx):
                patch = processed.crop((xs[col], ys[row], xs[col+1], ys[row+1]))
                patches.append(np.asarray(patch.resize((128, 128), Image.Resampling.BILINEAR), dtype=np.float32))
        scores = model.predict(np.stack(patches), batch_size=32, verbose=0)
        # Compare each tile with a larger, centered context crop.
        context = []
        for row in range(ny):
            for col in range(nx):
                cx, cy = (xs[col]+xs[col+1])/2, (ys[row]+ys[row+1])/2
                rx, ry = (xs[col+1]-xs[col])*0.75, (ys[row+1]-ys[row])*0.75
                crop = processed.crop((max(0,int(cx-rx)), max(0,int(cy-ry)), min(w,int(np.ceil(cx+rx))), min(h,int(np.ceil(cy+ry)))))
                context.append(np.asarray(crop.resize((128,128), Image.Resampling.BILINEAR), dtype=np.float32))
        contextual = model.predict(np.stack(context), batch_size=32, verbose=0)
        agreement = scores.argmax(axis=1) == contextual.argmax(axis=1)
        scores = (scores + contextual) / 2
        ordered = np.sort(scores, axis=1)
        accepted = agreement & (ordered[:,-1] >= 0.70) & ((ordered[:,-1]-ordered[:,-2]) >= 0.20)
        winners = np.argmax(scores, axis=1)
        st.session_state.prediction = {
            "mean": scores.mean(axis=0).tolist(),
            "winners": winners.tolist(),
            "accepted": accepted.tolist(),
            "grid": (ny, nx),
            "confidence": float(scores.max(axis=1).mean())
        }

# ==================================================
# ANALYSIS OUTPUT
# ==================================================

with right:

    st.subheader("Analysis Output")

    if st.session_state.prediction is not None:

        result = st.session_state.prediction
        probabilities = np.array(result["mean"])
        winners = np.array(result["winners"])
        ny, nx = result["grid"]
        accepted = np.array(result.get("accepted", [False]*len(winners)), dtype=bool)
        coverage = float(accepted.mean())
        shares = np.bincount(winners[accepted], minlength=len(class_names)) / len(winners)

        index = int(
            np.argmax(shares) if len(winners) > 1 else np.argmax(probabilities)
        )

        predicted = class_names[index]

        confidence = float(
            result["confidence"]
        )

        info = terrain_info[predicted]
        if coverage < 0.60:
            info = {"name": "Uncertain terrain", "description": "Too few patches meet the confidence and scale-agreement checks."}
        elif shares.max() / coverage < 0.70:
            info = {"name": "Mixed terrain", "description": "Accepted patches contain multiple predicted terrain types."}

        render_html(f"""
        <div class="result-card">

            <div class="eyebrow">
                TERRAIN ANALYSIS RESULT
            </div>

            <div class="result-name">
                {info["name"].upper()}
            </div>

            <div class="terrain-description">
                {info["description"]}
            </div>

        </div>
        """)

        # Confidence gauge

        gauge = go.Figure(go.Indicator(

            mode="gauge+number",

            value=confidence * 100,

            number={
                "suffix": "%",
                "font": {
                    "color": "#FFBA08",
                    "size": 40
                }
            },

            title={
                "text": "Mean Model Score",
                "font": {"size": 16}
            },

            gauge={

                "axis": {
                    "range": [0, 100],
                    "tickcolor": "#FFF4E6"
                },

                "bar": {
                    "color": "#FFBA08"
                },

                "bgcolor": "#370617",

                "bordercolor": "#E85D04",

                "steps": [

                    {
                        "range": [0, 40],
                        "color": "#6A040F"
                    },

                    {
                        "range": [40, 70],
                        "color": "#9D0208"
                    },

                    {
                        "range": [70, 100],
                        "color": "#DC2F02"
                    }

                ]
            }
        ))

        style_chart(gauge, 250)

        st.plotly_chart(
            gauge,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        # Class probability bars

        st.markdown("**Mean Multi-scale Class Scores**")
        st.caption(f"Analyzed {len(winners)} patches ({ny} × {nx}) at two scales.")
        st.metric("Accepted patch coverage", f"{coverage:.1%}")
        st.caption("Acceptance: score ≥ 70%, top-two margin ≥ 20 percentage points, and agreement across scales. These are heuristic thresholds, not validated safety guarantees.")

        for name, probability in sorted(

            zip(class_names, probabilities),

            key=lambda x: x[1],

            reverse=True

        ):

            percentage = float(
                probability * 100
            )

            render_html(f"""
            <div style="
                display:flex;
                justify-content:space-between;
                margin-top:14px;
                color:#FFF4E6;
            ">

                <span>
                    {terrain_info[name]["name"]}
                </span>

                <span>
                    {percentage:.2f}%
                </span>

            </div>

            <div style="
                background:#370617;
                height:12px;
                border-radius:8px;
                margin-top:7px;
                border:1px solid #9D0208;
            ">

                <div style="
                    background:linear-gradient(
                        90deg,
                        #DC2F02,
                        #FFBA08
                    );
                    width:{percentage}%;
                    height:10px;
                    border-radius:8px;
                "></div>

            </div>
            """)

        if len(winners) > 1:
            st.markdown("**Predicted Terrain Distribution**")
            for name, share in zip(class_names, shares):
                st.write(f"{terrain_info[name]['name']}: {share:.1%}")
                st.progress(float(share))
            palette = np.array([[int(terrain_info[n]["color"][i:i+2], 16) for i in (1, 3, 5)] for n in class_names], dtype=np.uint8)
            st.write(f"Uncertain: {1-coverage:.1%}")
            st.progress(float(1-coverage))
            grid = palette[winners.reshape(ny, nx)].copy()
            grid[~accepted.reshape(ny, nx)] = [128, 128, 128]
            overlay = Image.fromarray(grid).resize(image.size, Image.Resampling.NEAREST)
            st.image(Image.blend(image.convert("RGB"), overlay, 0.45), caption="Approximate patch-level terrain map", use_container_width=True)
            st.caption("Gray = uncertain. Distribution counts patches, not verified pixel coverage. Sky, rover and unknown objects may still be misclassified.")

        if sample_label is not None:

            if coverage < 0.60 or info["name"] == "Mixed terrain":
                st.warning("No single accepted sample prediction.")
            elif predicted == sample_label:

                st.success(
                    "Prediction matches the sample label."
                )

            else:

                st.warning(
                    "Expected terrain: "
                    + terrain_info[sample_label]["name"]
                )

        if coverage < 0.60:

            st.warning(
                "Low accepted patch coverage. "
                "Try a clearer terrain patch."
            )

        st.caption(
            "Scores use temperature-scaled model outputs averaged across two crops, "
            "not a guaranteed probability of correctness."
        )

    else:

        render_html("""
        <div class="waiting-card">

            <div class="scan-icon">
                ◎
            </div>

            <h3>Awaiting Analysis</h3>

            Select a terrain image to initialize
            the classification system.

        </div>
        """)

# ==================================================
# TERRAIN EXPLORER
# ==================================================

section("02", "TERRAIN EXPLORER")

st.header("Discover the Martian Terrain")

st.caption(
    "Four distinct surface categories "
    "from NASA's AI4MARS dataset."
)

cols = st.columns(4)

for i, (col, name) in enumerate(
    zip(cols, class_names)
):

    with col:

        info = terrain_info[name]

        sample = (
            BASE / "sample_images"
            / f"{name}_1.jpg"
        )

        if sample.exists():

            st.image(
                str(sample),
                use_container_width=True
            )

        render_html(f"""
        <div class="terrain-card"
             style="border-top:4px solid {info['color']}">

            <div class="terrain-index">
                TERRAIN / 0{i+1}
            </div>

            <div class="terrain-name">
                {info['name']}
            </div>

            <div class="terrain-description">
                {info['description']}
            </div>

        </div>
        """)

# ==================================================
# MODEL INTELLIGENCE
# ==================================================

section("03", "MODEL INTELLIGENCE")

st.header("Behind the Intelligence")

tab1, tab2, tab3, tab4 = st.tabs([

    "Neural Architecture",

    "Model Performance",

    "Dataset Intelligence",

    "Sample Predictions"

])

# ==================================================
# TAB 1 — ARCHITECTURE
# ==================================================

with tab1:

    st.subheader("Inside the Neural Network")

    st.caption(
        "From raw Martian imagery to "
        "terrain classification."
    )

    render_html(
        '<div class="network-panel">'
        + create_architecture()
        + '</div>'
    )

    st.caption(
        "Schematic visualization. Spatial dimensions "
        "are shown after max pooling. Rescaling and "
        "training-only augmentation precede the "
        "convolutional blocks."
    )

    cols = st.columns(4)

    architecture_stats = [

        ("04", "Convolution Blocks"),

        ("256", "Feature Channels"),

        ("128", "Dense Neurons"),

        ("40%", "Dropout")

    ]

    for col, (value, label) in zip(
        cols, architecture_stats
    ):

        with col:

            st.metric(label, value)

    st.subheader("How the Model Works")

    cols = st.columns(4)

    stages = [

        (
            "01",
            "Preprocessing",
            "Split large images into patches, resize to 128 x 128 and "
            "normalize pixel intensities."
        ),

        (
            "02",
            "Feature Extraction",
            "Convolutional filters learn "
            "edges, textures and patterns."
        ),

        (
            "03",
            "Feature Aggregation",
            "Global average pooling summarizes "
            "the 256 feature channels."
        ),

        (
            "04",
            "Classification",
            "Dense layers and softmax generate "
            "four terrain scores."
        )

    ]

    for col, stage in zip(cols, stages):

        with col:

            process_card(*stage)

# ==================================================
# TAB 2 — MODEL PERFORMANCE
# ==================================================

with tab2:

    st.subheader("Model Evolution")

    a, b, c, d = st.columns(4)

    a.metric("CNN V1", "80.0%")

    b.metric(
        "CNN V2",
        "84.5%",
        "+4.5 pp"
    )

    c.metric("Correct Predictions", "507/600")

    d.metric("Calibration Temperature", "1.2154")

    a, b = st.columns(2)

    # Accuracy comparison

    with a:

        st.markdown("**Accuracy Comparison**")

        fig = go.Figure(go.Bar(

            x=["CNN V1", "CNN V2"],

            y=[80, 84.5],

            marker_color=[
                "#9D0208",
                "#F48C06"
            ],

            text=["80.0%", "84.5%"],

            textposition="outside",

            width=0.45

        ))

        style_chart(fig, 350)

        fig.update_yaxes(
            range=[0, 100],
            title="Accuracy (%)",
            gridcolor="#6A040F"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Correct and incorrect predictions

    with b:

        st.markdown("**Prediction Outcomes**")

        fig = go.Figure(go.Pie(

            labels=[
                "Correct",
                "Incorrect"
            ],

            values=[507, 93],

            hole=0.73,

            marker=dict(
                colors=[
                    "#FFBA08",
                    "#9D0208"
                ],
                line=dict(
                    color="#370617",
                    width=3
                )
            ),

            textinfo="percent",

            sort=False

        ))

        style_chart(fig, 350)

        fig.update_layout(

            annotations=[dict(

                text="<b>84.5%</b><br>Accuracy",

                x=0.5,

                y=0.5,

                font_size=24,

                showarrow=False

            )],

            legend=dict(
                orientation="h",
                y=-0.12
            )

        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Interactive confusion matrix

    st.subheader("Classification Analysis")

    a, b = st.columns(2)

    with a:

        st.markdown("**Confusion Matrix**")

        cm = [

            [128, 5, 13, 4],

            [26, 124, 0, 0],

            [16, 2, 131, 1],

            [2, 20, 4, 124]

        ]

        labels = [
            "Soil",
            "Bedrock",
            "Sand",
            "Big Rock"
        ]

        fig = go.Figure(go.Heatmap(

            z=cm,

            x=labels,

            y=labels,

            text=cm,

            texttemplate="%{text}",

            colorscale=[

                [0, "#03071E"],

                [0.20, "#370617"],

                [0.40, "#9D0208"],

                [0.70, "#E85D04"],

                [1, "#FFBA08"]

            ],

            showscale=True,

            hovertemplate=(
                "Actual: %{y}<br>"
                "Predicted: %{x}<br>"
                "Count: %{z}"
                "<extra></extra>"
            )

        ))

        style_chart(fig, 400)

        fig.update_xaxes(
            title="Predicted Terrain"
        )

        fig.update_yaxes(
            title="Actual Terrain",
            autorange="reversed"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with b:

        st.markdown("**Class-wise Performance**")

        report = pd.DataFrame({

            "Terrain": labels,

            "Precision": [
                0.74, 0.82, 0.89, 0.96
            ],

            "Recall": [
                0.85, 0.83, 0.87, 0.83
            ],

            "F1-score": [
                0.80, 0.82, 0.88, 0.89
            ]

        })

        fig = go.Figure()

        for metric, color in zip(

            ["Precision", "Recall", "F1-score"],

            ["#9D0208", "#E85D04", "#FFBA08"]

        ):

            fig.add_trace(go.Bar(

                name=metric,

                x=report["Terrain"],

                y=report[metric],

                marker_color=color

            ))

        style_chart(fig, 400)

        fig.update_layout(
            barmode="group"
        )

        fig.update_yaxes(
            range=[0, 1.05],
            gridcolor="#6A040F"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with st.expander("Detailed classification report"):

        st.dataframe(
            report,
            hide_index=True,
            use_container_width=True
        )

    st.info(
        "CNN V2 improved test accuracy by "
        "4.5 percentage points and produced "
        "27 more correct predictions than CNN V1."
    )

# ==================================================
# TAB 3 — DATASET INTELLIGENCE
# ==================================================

with tab3:

    st.subheader("NASA AI4MARS Dataset")

    st.caption(
        "Real Curiosity rover navigation-camera imagery "
        "converted into balanced terrain patches."
    )

    cols = st.columns(4)

    data_stats = [

        ("4,000", "Total Patches"),

        ("2,800", "Training"),

        ("600", "Validation"),

        ("600", "Testing")

    ]

    for col, (value, label) in zip(
        cols, data_stats
    ):

        with col:

            st.metric(label, value)

    a, b = st.columns(2)

    # Dataset donut chart

    with a:

        st.markdown("**Dataset Split**")

        fig = go.Figure(go.Pie(

            labels=[
                "Training",
                "Validation",
                "Testing"
            ],

            values=[
                2800,
                600,
                600
            ],

            hole=0.73,

            marker=dict(

                colors=[
                    "#DC2F02",
                    "#F48C06",
                    "#FFBA08"
                ],

                line=dict(
                    color="#370617",
                    width=3
                )

            ),

            textinfo="percent",

            sort=False

        ))

        style_chart(fig, 380)

        fig.update_layout(

            annotations=[dict(

                text="<b>4,000</b><br>Patches",

                x=0.5,

                y=0.5,

                font_size=24,

                showarrow=False

            )],

            legend=dict(
                orientation="h",
                y=-0.1
            )

        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Balanced dataset chart

    with b:

        st.markdown(
            "**Balanced Terrain Distribution**"
        )

        fig = go.Figure()

        names = [
            "Soil",
            "Bedrock",
            "Sand",
            "Big Rock"
        ]

        fig.add_trace(go.Bar(

            name="Training",

            y=names,

            x=[700] * 4,

            orientation="h",

            marker_color="#DC2F02"

        ))

        fig.add_trace(go.Bar(

            name="Validation",

            y=names,

            x=[150] * 4,

            orientation="h",

            marker_color="#F48C06"

        ))

        fig.add_trace(go.Bar(

            name="Testing",

            y=names,

            x=[150] * 4,

            orientation="h",

            marker_color="#FFBA08"

        ))

        style_chart(fig, 380)

        fig.update_layout(
            barmode="stack",
            legend=dict(
                orientation="h",
                y=-0.15
            )
        )

        fig.update_xaxes(
            range=[0, 1050],
            title="Number of Patches",
            gridcolor="#6A040F"
        )

        fig.update_yaxes(
            autorange="reversed"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Data processing pipeline

    st.subheader("From Rover Imagery to CNN")

    cols = st.columns(4)

    stages = [

        (
            "01",
            "NASA Imagery",
            "Collect Curiosity rover "
            "images and segmentation masks."
        ),

        (
            "02",
            "Terrain Extraction",
            "Extract 128 x 128 patches with "
            "at least 90% class purity."
        ),

        (
            "03",
            "Class Balancing",
            "Select 1,000 patches per terrain "
            "class across all splits."
        ),

        (
            "04",
            "Model Training",
            "Train and evaluate the CNN "
            "using separate dataset splits."
        )

    ]

    for col, stage in zip(cols, stages):

        with col:

            process_card(*stage)

    st.link_button(

        "Explore the Official NASA Dataset",

        "https://data.nasa.gov/dataset/"
        "ai4mars-a-dataset-for-terrain-aware-"
        "autonomous-driving-on-mars"

    )

# ==================================================
# TAB 4 — SAMPLE PREDICTIONS
# ==================================================

with tab4:

    st.subheader("MarsGuard in Action")

    st.caption(
        "Predictions on held-out terrain patches."
    )

    path = BASE / "predictions.png"

    if path.exists():

        st.image(
            str(path),
            use_container_width=True
        )

    else:

        st.info(
            "Prediction visualization unavailable."
        )

    st.subheader("Explore the Test Samples")

    for name in class_names:

        st.markdown(
            "**" + terrain_info[name]["name"] + "**"
        )

        samples = sorted(

            (BASE / "sample_images").glob(
                f"{name}_*.jpg"
            )

        )[:5]

        if samples:

            cols = st.columns(5)

            for col, sample in zip(cols, samples):

                with col:

                    st.image(
                        str(sample),
                        use_container_width=True
                    )

# ==================================================
# PROJECT CHALLENGES
# ==================================================

section("04", "ENGINEERING CHALLENGES")

st.header("Building MarsGuard")

cols = st.columns(4)

challenges = [

    (
        "01",
        "Class Imbalance",
        "Balanced all four terrain categories "
        "through controlled patch selection."
    ),

    (
        "02",
        "Unlabeled Pixels",
        "Filtered segmentation masks using "
        "a 90% terrain purity threshold."
    ),

    (
        "03",
        "Overfitting",
        "Applied augmentation, dropout, "
        "batch normalization and early stopping."
    ),

    (
        "04",
        "Data Leakage",
        "Split source images before extracting "
        "training and testing patches."
    )

]

for col, challenge in zip(cols, challenges):

    with col:

        process_card(*challenge)

# ==================================================
# MODEL LIMITATIONS
# ==================================================

with st.expander("Model Limitations"):

    st.markdown("""

    - Designed for predominantly single-class
      Martian terrain patches.

    - Full-image analysis uses approximate patch classification, not pixel-level segmentation.

    - Performance on arbitrary images is not established.

    - Related or near-duplicate rover images may
      remain across dataset splits.

    - Not validated for autonomous rover navigation.

    - Temperature scaling was fitted on validation patches; calibration on unfamiliar images is unverified.

    - Multi-scale agreement and rejection thresholds are heuristics; unknown objects may still receive high scores.

    - Reported test accuracy measures original single-patch classification, not the new multi-scale pipeline.

    """)

# ==================================================
# FOOTER
# ==================================================

render_html("""
<div class="footer-panel">

    <div class="footer-brand">
        MARSGUARD
    </div>

    <p style="
        color:#F48C06;
        letter-spacing:3px;
        font-size:12px;
        margin-top:15px;
    ">
        DEEP LEARNING MEETS PLANETARY EXPLORATION
    </p>

    <p style="
        color:#FFF4E6;
        font-size:13px;
    ">
        NASA AI4MARS · TensorFlow · Calibrated V2
    </p>

    <p style="
        color:#FAA307;
        font-size:12px;
    ">
        Neural Networks & Deep Learning Project
    </p>

</div>
""")
