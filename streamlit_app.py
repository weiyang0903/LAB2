import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)

name = st.text_input("Enter your name:")
if name:
    st.success(f"Hello, {name}!")
    st.write("This is a simple Streamlit app that greets the user by name.")
else:
    st.info("Please enter your name above to see the greeting.")