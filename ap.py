import streamlit as st

st.set_page_config(page_title="Plant Disease Detection Chatbot", page_icon="🌿")

st.title("🌿 Plant Disease Detection Chatbot")
st.write("Ask me about your plant's symptoms and I will detect the disease and suggest treatment!")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Function for rule-based disease detection
def detect_disease(symptom):
    symptom = symptom.lower()
    disease = ""
    treatment = ""

    if "brown spots" in symptom and "curling" in symptom:
        disease = "Leaf Spot"
        treatment = "Remove infected leaves, use fungicide, avoid overhead watering."
    elif "yellow leaves" in symptom and "stunted" in symptom:
        disease = "Nutrient Deficiency"
        treatment = "Use fertilizers rich in N, P, K to improve plant health."
    elif "wilting" in symptom:
        disease = "Root Rot"
        treatment = "Check soil drainage, reduce watering, remove affected roots."
    elif "white powder" in symptom or "powdery" in symptom:
        disease = "Powdery Mildew"
        treatment = "Apply sulfur-based fungicide and improve air circulation."
    elif "yellow leaves" in symptom:
        disease = "Chlorosis"
        treatment = "Ensure sufficient sunlight and proper watering."
    else:
        disease = "No specific disease detected"
        treatment = "Monitor plant and provide general care."

    return disease, treatment

# User input
user_input = st.text_input("Type your plant symptoms here:")

# Process input when user presses Enter
if user_input:
    disease, treatment = detect_disease(user_input)
    
    # Save chat history
    st.session_state.chat_history.append(("You", user_input))
    st.session_state.chat_history.append(("Bot", f"Disease: {disease}\nTreatment: {treatment}"))

# Display chat history
for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"**You:** {message}")
    else:
        st.markdown(f"**Bot:** {message}")
