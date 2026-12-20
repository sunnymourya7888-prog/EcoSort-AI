
import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="EcoSort AI",
    page_icon="♻️",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: #f3f8f4;
}
.block-container {
    max-width: 1050px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #075b35, #16834b);
    padding: 35px 25px;
    border-radius: 20px;
    color: white;
    text-align: center;
}
.hero h1 {
    color: white;
    font-size: 42px;
    margin-bottom: 5px;
}
.hero p {
    color: #e1f5e8;
    font-size: 17px;
}
.section-title {
    color: #12643b;
    font-weight: 800;
}
.info-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #dce9df;
    margin-bottom: 12px;
    min-height: 130px;
}
.info-card h3 {
    color: #176b40;
}
.stButton > button {
    background: #16834b;
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 48px;
    font-weight: 600;
}
.stButton > button:hover {
    background: #075b35;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown("""
<div class="hero">
    <h1>♻️ EcoSort AI</h1>
    <p>Smart Waste. Smarter Future.</p>
    <p>Making waste classification easier and more responsible.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.info(
    "DEMO MODE: This version provides manually selected "
    "waste categories and disposal guidance. Automatic AI "
    "image recognition is not connected yet."
)

# ---------- INTRODUCTION ----------
st.markdown(
    '<h2 class="section-title">🌍 Smart Waste Classification</h2>',
    unsafe_allow_html=True
)

st.write(
    "Explore different waste categories, upload an image "
    "and learn how to dispose of waste responsibly."
)

# ---------- IMAGE UPLOAD ----------
st.markdown("### 📸 Upload Waste Image")

uploaded_file = st.file_uploader(
    "Choose a JPG, JPEG or PNG image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    try:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(
            image,
            caption="Uploaded Waste Image",
            use_container_width=True
        )
    except Exception:
        st.error("Unable to read this image.")

st.divider()

# ---------- CATEGORY CARDS ----------
st.markdown(
    '<h2 class="section-title">♻️ Explore Waste Categories</h2>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card">
        <h3>♻️ Recyclable</h3>
        Paper, cardboard, glass and suitable plastics.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h3>🌱 Organic</h3>
        Food scraps, fruit peels and garden waste.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h3>🗑️ General Waste</h3>
        Items that cannot be recycled through local systems.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h3>🔋 Special Disposal</h3>
        Batteries, electronics and items needing special collection.
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ---------- GUIDANCE ----------
st.markdown(
    '<h2 class="section-title">🔍 Disposal Guidance</h2>',
    unsafe_allow_html=True
)

guidance = {
    "Recyclable": (
        "♻️ Recyclable",
        "Paper, cardboard, glass and suitable plastics.",
        "Keep recyclable materials clean and dry. Follow local "
        "recycling collection rules."
    ),
    "Organic": (
        "🌱 Organic",
        "Fruit peels, vegetable scraps and garden waste.",
        "Separate organic waste for composting where facilities "
        "are available."
    ),
    "General Waste": (
        "🗑️ General Waste",
        "Items that cannot be recycled through local systems.",
        "Use the appropriate general waste bin according to "
        "local collection rules."
    ),
    "E-waste or Special Disposal": (
        "🔋 E-waste or Special Disposal",
        "Batteries, electronic devices and certain lamps.",
        "Do not mix with household waste. Use an authorized "
        "e-waste or special collection facility."
    )
}

category = st.selectbox(
    "Select a waste category",
    list(guidance.keys())
)

if st.button("Show Disposal Guidance", use_container_width=True):
    title, examples, advice = guidance[category]

    st.success("Guidance displayed successfully!")

    st.markdown(f"### {title}")
    st.write("**Examples:** " + examples)
    st.write("**Responsible Disposal:** " + advice)

    st.caption(
        "Demo guidance is manually selected, not an AI-generated result."
    )

st.divider()

# ---------- ABOUT ----------
st.markdown(
    '<h2 class="section-title">💡 About EcoSort AI</h2>',
    unsafe_allow_html=True
)

st.write(
    "EcoSort AI is a smart waste management project designed "
    "to make waste sorting easier and promote responsible disposal."
)

st.markdown("### 🛠️ Technologies Used")

st.write(
    "Python • Streamlit • Pillow"
)

st.markdown("### 🚀 Future Development")

st.write("""
- AI-powered automatic waste recognition
- Smarter waste classification
- More detailed recycling recommendations
- Improved waste management awareness
""")

st.divider()

st.markdown("""
<div style="text-align:center; padding:15px;">
    <h3 style="color:#176b40;">♻️ EcoSort AI</h3>
    <p>Built for a cleaner and smarter future.</p>
    <p style="color:#718078;">Developed by Sunny Mourya</p>
</div>
""", unsafe_allow_html=True)
