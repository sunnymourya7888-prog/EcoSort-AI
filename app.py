
import streamlit as st
from PIL import Image
from google import genai
from google.genai import types
import io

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
    "Upload a waste image and let AI help identify "
    "its category and responsible disposal method."
)

uploaded_file = st.file_uploader(
    "Upload a waste image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Your uploaded image",
        use_container_width=True
    )

    if st.button("✨ Analyze with AI", use_container_width=True):
        api_key = st.secrets.get("GEMINI_API_KEY", "")

        if not api_key:
            st.warning(
                "AI setup is not complete yet. "
                "We will connect the AI API next."
            )
        else:
            try:
                with st.spinner("AI is analyzing your image..."):
                    client = genai.Client(api_key=api_key)

                    buffer = io.BytesIO()
                    image.save(buffer, format="JPEG")

                    prompt = """
                    Analyze this waste image.

                    Identify the visible object and classify it
                    into one category:
                    1. Recyclable
                    2. Organic
                    3. General Waste
                    4. E-waste or Special Disposal

                    Give:
                    - Object name
                    - Waste category
                    - Reason for classification
                    - Responsible disposal recommendation

                    If the image is unclear, say so.
                    Do not claim certainty when uncertain.
                    For hazardous or electronic waste, recommend
                    an authorized collection facility.
                    """

                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=[
                            prompt,
                            types.Part.from_bytes(
                                data=buffer.getvalue(),
                                mime_type="image/jpeg"
                            )
                        ]
                    )

                st.success("Analysis completed!")
                st.subheader("🔍 AI Analysis")
                st.write(response.text)

            except Exception as e:
                st.error("Analysis failed. Please try again.")
                st.caption(str(e))

st.divider()

st.subheader("♻️ Waste Categories")

col1, col2 = st.columns(2)

with col1:
    st.info("♻️ Recyclable\n\nPaper, cardboard, glass and suitable plastics.")

    st.success("🌱 Organic\n\nFood scraps and garden waste.")

with col2:
    st.warning("🗑️ General Waste\n\nItems that cannot be recycled through available local systems.")

    st.error("🔋 Special Disposal\n\nBatteries, electronics and other items requiring special collection.")

st.divider()

st.caption(
    "EcoSort AI | Built for a smarter and cleaner future 🌍"
)
