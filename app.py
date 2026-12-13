import streamlit as st
import joblib

model = joblib.load("spam_model.pkl")

st.title("Spam Detector")
st.write("ENTER ANY MESSAGE.")

text = st.text_area("Message")

if st.button("Check it Now"):
    if text.strip() == "":
        st.warning("Enter message.")
    else:
        result = model.predict([text])[0]
        prob = model.predict_proba([text])[0][1]
        if result == 1:
            st.error(f"it's SPAM ({prob:.0%} )")
        else:
            st.success(f"normal message ({1 - prob:.0%} )")