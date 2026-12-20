
import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="EcoSort AI",
    page_icon="♻️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #f4faf5;
}
.main-title {
    color: #147d43;
    font-size: 42px;
    font-weight: 800;
}
.subtitle {
    color: #52665a;
    font-size: 17px;
}
div.stButton > button {
    background: #16834b;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px 22px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">♻️ EcoSort AI</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Smart Waste. Smarter Future.</div>',
    unsafe_allow_html=True
)

st.divider()

st.header("🌍 Smart Waste Classification")
st.write(
    "Upload a waste image and explore responsible "
    "waste disposal guidance."
)

st.info(
    "Demo Mode: This version does not perform AI image "
    "recognition. Select a category manually to explore guidance."
)

uploaded_file = st.file_uploader(
    "Upload a waste image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    try:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(
            image,
            caption="Your uploaded image",
            use_container_width=True
        )
    except Exception:
        st.error("Unable to read this image.")

st.subheader("🔍 Explore Waste Categories")

category = st.selectbox(
    "Choose the category",
    [
        "Recyclable",
        "Organic",
        "General Waste",
        "E-waste or Special Disposal"
    ]
)

guidance = {
    "Recyclable": (
        "Examples: Paper, cardboard, glass and suitable plastics.",
        "Keep recyclable items clean and dry. Follow your local "
        "recycling collection rules."
    ),
    "Organic": (
        "Examples: Fruit peels, vegetable scraps and garden waste.",
        "Separate organic waste for composting where facilities "
        "are available."
    ),
    "General Waste": (
        "Examples: Items that cannot be recycled through local systems.",
        "Place in the appropriate general waste bin according "
        "to local collection rules."
    ),
    "E-waste or Special Disposal": (
        "Examples: Batteries, electronic devices and certain lamps.",
        "Do not mix with household waste. Use an authorized "
        "e-waste or special collection facility."
    )
}

if st.button("Show Disposal Guidance", use_container_width=True):
    examples, advice = guidance[category]

    st.success("Demo guidance displayed!")
    st.subheader("Selected Category")
    st.write(category)

    st.subheader("Examples")
    st.write(examples)

    st.subheader("Responsible Disposal")
    st.write(advice)

    st.caption(
        "Note: This is manually selected demo guidance, "
        "not an AI-generated classification."
    )

st.divider()

st.subheader("♻️ Waste Categories")

col1, col2 = st.columns(2)

with col1:
    st.info("♻️ Recyclable\n\nPaper, cardboard, glass and suitable plastics.")
    st.success("🌱 Organic\n\nFood scraps and garden waste.")

with col2:
    st.warning("🗑️ General Waste\n\nItems that cannot be recycled locally.")
    st.error("🔋 Special Disposal\n\nBatteries and electronics.")

st.divider()

st.caption(
    "EcoSort AI | Built for a smarter and cleaner future 🌍"
)
