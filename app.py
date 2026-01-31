import streamlit as st

# Page configuration
st.set_page_config(page_title="Plant Disease Detection", page_icon="🌱", layout="centered")

st.title("🌿 Plant Disease Detection System")
st.write("Detect plant diseases based on symptoms and get treatment suggestions.")

# Symptom selection
st.subheader("Select the symptoms observed in your plant:")

yellow_leaves = st.checkbox("Yellow Leaves")
brown_spots = st.checkbox("Brown Spots")
leaf_curling = st.checkbox("Leaf Curling")
wilting = st.checkbox("Wilting")
powdery_coating = st.checkbox("Powdery White Coating")
stunted_growth = st.checkbox("Stunted Growth")

# Detect Disease
st.subheader("Disease Detection Result")

if st.button("Detect Disease"):
    disease = ""
    treatment = ""

    # Rule-based logic
    if brown_spots and leaf_curling:
        disease = "Leaf Spot"
        treatment = "Remove infected leaves, use fungicide, avoid overhead watering."
    elif yellow_leaves and stunted_growth:
        disease = "Nutrient Deficiency"
        treatment = "Use appropriate fertilizers rich in Nitrogen, Phosphorus, and Potassium."
    elif wilting:
        disease = "Root Rot"
        treatment = "Check soil drainage, reduce watering, remove affected roots."
    elif powdery_coating:
        disease = "Powdery Mildew"
        treatment = "Apply sulfur-based fungicide, improve air circulation."
    elif yellow_leaves:
        disease = "Chlorosis"
        treatment = "Ensure sufficient sunlight and proper watering."
    else:
        disease = "No specific disease detected"
        treatment = "Monitor plant and provide general care."

    # Display results
    st.success(f"Detected Disease: {disease}")
    st.info(f"Suggested Treatment: {treatment}")
