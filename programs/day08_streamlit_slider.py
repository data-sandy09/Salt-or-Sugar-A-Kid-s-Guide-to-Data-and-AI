# Day 8 - Your first Streamlit toy app (needs:  pip install streamlit)
# Run it with:   streamlit run day08_streamlit_slider.py
import streamlit as st

st.title("My Snack Detective")
snacks = st.slider("How many snacks did you eat today?", 0, 20, 3)
st.write("You ate", snacks, "snacks.")
if snacks > 10:
    st.warning("That is a lot of snacks, detective!")
st.bar_chart({"snacks": [snacks]})


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a second slider for the snacks you ate yesterday.
#   - Show a warning when today is more than yesterday.
