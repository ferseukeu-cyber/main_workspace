import streamlit as st

#title
st.title("angel's first web app!")
#header
st.header("This is a header")
#subheader
st.subheader("This is a subheader")
#text
st.text("This is some text")
st.write("This is some text using write")
#caption
st.caption("This is a caption")

#button
if st.button("Click me!"):
    st.write("Button clicked!")
    st.balloons()

#image
st.image("https://i.pinimg.com/736x/aa/4c/d6/aa4cd6211547696cad15132938dff6c8.jpg")
 