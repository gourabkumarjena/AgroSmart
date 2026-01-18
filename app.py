import streamlit as st
import model_utils
import time

# Set page configuration
st.set_page_config(
    page_title="AgroSmart - AI for Sustainability",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        color: white;
        background-color: #2e7d32;
        border-radius: 20px;
        height: 3em;
        width: 100%;
        border: none;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #1b5e20;
        border: none;
    }
    .title-text {
        color: #1b5e20;
        font-size: 3em; 
        font-weight: bold;
        text-align: center;
        margin-bottom: 0px;
    }
    .subtitle-text {
        color: #43a047;
        font-size: 1.5em;
        text-align: center;
        margin-bottom: 30px;
    }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Sustainability Tips Database
SUSTAINABILITY_TIPS = {
    "rice": "Rice is water-intensive. Use **Alternate Wetting and Drying (AWD)** to reduce water use by 30% and methane emissions by 48%.",
    "maize": "Maize is a heavy feeder. Rotate with legumes like beans to replenish soil Nitrogen naturally.",
    "chickpea": "Excellent **Nitrogen-fixer**. Needs minimal fertilizers. Good for soil health restoration.",
    "kidneybeans": "Intercrop with maize to reduce pests and improve soil structure.",
    "pigeonpeas": "Deep root system helps prevention soil erosion and improves water infiltration.",
    "mothbeans": "Highly drought-tolerant. Perfect for arid regions to prevent desertification.",
    "mungbean": "Short duration crop. Incorporate residues into soil to improve organic carbon.",
    "blackgram": "Improves soil fertility. Can be grown as a cover crop to prevent erosion.",
    "lentil": "Requires very little water. Great for rainfed agriculture.",
    "pomegranate": "Uses high-value drip irrigation. Mulching is recommended to conserve soil moisture.",
    "banana": "Heavy feeder. Use compost and organic manure. Drip irrigation saves 45% water.",
    "mango": "Long-term carbon sequestration. Plant cover crops between trees to prevent erosion.",
    "grapes": "Use drip irrigation. cover crops can manage weeds without herbicides.",
    "watermelon": "Mulching is essential to retain moisture and reduce weed growth.",
    "muskmelon": "Sensitive to waterlogging. Use raised beds for better drainage.",
    "apple": "Integrate pest management (IPM) to reduce chemical pesticide use.",
    "orange": "Citrus orchards can be intercropped with legumes for nitrogen.",
    "papaya": "Fast growing. maintain soil organic matter with mulch.",
    "coconut": "Intercrop with spices or cocoa. Coconut husks enrich the soil.",
    "cotton": "Pest-prone. Use **Bt-cotton** judiciously and adopt Integrated Pest Management.",
    "jute": "Biodegradable fiber. processing (retting) should be done in community tanks to prevent water pollution.",
    "coffee": "Shade-grown coffee supports biodiversity and bird populations."
}

def main():
    # Header
    st.markdown('<div class="title-text">AgroSmart 🌱</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle-text">AI-Powered Sustainable Crop Recommendation</div>', unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.header("About AgroSmart")
    st.sidebar.info(
        "AgroSmart uses AI to recommend the most sustainable crop for your specific soil and weather conditions. "
        "It aligns with **SDG 2 (Zero Hunger)** and **SDG 12 (Responsible Consumption)**."
    )
    st.sidebar.markdown("---")
    st.sidebar.markdown("**Powered by:** Hugging Face & Streamlit")

    # Load Model
    with st.spinner("Loading AI Model from Hugging Face..."):
        classifier = model_utils.load_model()
    
    if classifier is None:
        st.error("Failed to load model. Please check your internet connection or model availability.")
        return

    # Main Input Form
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Soil Conditions")
        n = st.slider("Nitrogen (N)", 0, 140, 90)
        p = st.slider("Phosphorous (P)", 0, 145, 42)
        k = st.slider("Potassium (K)", 0, 205, 43)
        ph = st.slider("pH Level", 0.0, 14.0, 6.5, 0.1)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Weather Conditions")
        temp = st.number_input("Temperature (°C)", -10.0, 60.0, 20.0)
        hum = st.number_input("Humidity (%)", 0.0, 100.0, 82.0)
        rain = st.number_input("Rainfall (mm)", 0.0, 3000.0, 200.0)
        st.markdown('</div>', unsafe_allow_html=True)

    # Predict Button
    button_col1, button_col2, button_col3 = st.columns([1, 2, 1])
    with button_col2:
        predict_btn = st.button("🌱 Recommend Sustainable Crop")

    if predict_btn:
        data = {
            "N": n, "P": p, "K": k,
            "Temperature": temp, "Humidity": hum,
            "pH": ph, "Rainfall": rain
        }
        
        with st.spinner("Analyzing soil data..."):
            predicted_crop, score = model_utils.predict_crop(classifier, data)
            time.sleep(1) # UX pause
            
        # Display Result
        st.markdown("---")
        st.markdown(f"<h2 style='text-align: center; color: #1b5e20;'>Top Recommendation: {predicted_crop.capitalize()}</h2>", unsafe_allow_html=True)
        st.markdown(f"<p style='text-align: center;'>Confidence: {score:.2%}</p>", unsafe_allow_html=True)
        
        # Sustainability Insight
        st.markdown('<div class="card" style="background-color: #e8f5e9; border: 1px solid #c8e6c9;">', unsafe_allow_html=True)
        st.subheader("🌍 Sustainability Insight")
        
        tip = SUSTAINABILITY_TIPS.get(predicted_crop.lower(), "Ensure to follow organic farming practices to maintain soil health.")
        st.write(tip)
        st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
