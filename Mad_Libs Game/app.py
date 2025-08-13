import streamlit as st

# Streamlit app title
st.title("🎭 Mad Libs Game!")

st.sidebar.header("Fill in the blanks")

# Taking user inputs
noun = st.sidebar.text_input("Enter a noun")
verb = st.sidebar.text_input("Enter a verb")
adjective = st.sidebar.text_input("Enter an adjective")
place = st.sidebar.text_input("Enter a place")
animal = st.sidebar.text_input("Enter an animal")

# Button to generate the Mad Libs
if st.button("Generate Mad Libs"):
    # if-elif conditions to select sentence based on inputs
    if place and adjective and animal and verb:
        sentence = f"Once upon a time in {place}, there was a {adjective} {animal} who loved to {verb}."
    elif animal and place and noun:
        sentence = f"The {noun} decided to go to {place} to find a new {animal}."
    elif adjective and animal and verb and place:
        sentence = f"Every day, the {adjective} {animal} would {verb} around {place}."
    elif place and noun and adjective and animal:
        sentence = f"In the land of {place}, a {noun} and a {adjective} {animal} became best friends."
    else:
        sentence = "Please fill in enough fields to generate a Mad Libs!"

    st.subheader("Here's your Mad Libs!")
    st.write(sentence)

# Footer
st.markdown(
    """
    <style>
    footer {
        visibility: hidden;
    }
    .footer-custom {
        position: fixed;
        bottom: 10px;
        left: 10px;
        color: #333;
        font-size: 14px;
    }
    </style>
    <div class="footer-custom">
        Shagufta Zakir
    </div>
    """,
    unsafe_allow_html=True,
)
