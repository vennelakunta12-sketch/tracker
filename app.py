import streamlit as st
name=st.text_input("Enter your name")
st.write("Hello",name)
age=st.number_input("Enter your age:",min_value=0,max_value=100)
st.write("Age:",age)
branch=st.selectbox("select your branch",["cse","ece","mech"]);
st.write("Branch:",branch)
gender=st.radio("Gender:",["male","female","other"]);
st.write("Gender:",gender)
color=st.color_picker("pick a color:")
st.write("selected color:",color)
dark_mode=st.toggle("enable dark mode")
if dark_mode:
    st.write("dark mode is enabled")
else:
    st.write("dark mode is disabled")
if st.button("submit"):
    st.write("form submitted successfully")
st.title("sidebar")
st.sidebar.header("sidebar")
st.sidebar.write("This is the sidebar")
st.sidebar.button("Click me in sidebar")    