
import streamlit as st

st.set_page_config(
    page_title="RGB Color Mixer",
    page_icon="🎨",
    layout="centered"
)

st.title("🎨 RGB Color Mixer")
st.write("Adjust the sliders to mix your own colors!")

# RGB sliders
r = st.slider("🔴 Red", 0, 255, 0)
g = st.slider("🟢 Green", 0, 255, 0)
b = st.slider("🔵 Blue", 0, 255, 0)

# Generate color
color = f"#{r:02x}{g:02x}{b:02x}"

# Display RGB values
st.subheader("Selected RGB Values")
st.write(f"Red: {r} | Green: {g} | Blue: {b}")

st.write(f"**HEX Code:** {color}")

# Color preview
st.markdown(
    f"""
    <div style="
        background-color: {color};
        height: 200px;
        width: 100%;
        border-radius: 15px;
        border: 2px solid black;
    ">
    </div>
    """,
    unsafe_allow_html=True
)

st.success(f"Your selected color is {color}")
