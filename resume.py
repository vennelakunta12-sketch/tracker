import streamlit as st
st.markdown("""
<style>
.stApp {
    background-image: url("https://www.shutterstock.com/image-vector/back-school-seamless-pattern-background-hand-2724463927?trackingId=fe00abc8-9715-4679-b24b-79da537fac00&listId=searchResults");
    background-size: cover;
    font-family: 'Arial', sans-serif;
    color: blue;
    text-align: center;
}
</style>                
""",unsafe_allow_html=True) 

st.set_page_config(page_title=" IDreams Academy", layout="wide")
st.title("This is place where you can learn new skills")
if "expenses" not in st.session_state:
    st.session_state.expenses = []
col1, col2 = st.columns(2)
with col1:  
    st.subheader("Courses")
    with st.form("Courses form"):
        title = st.text_input("Courses Title")
        coursecost = st.number_input("coursecost", min_value=0,max_value=5000)
        Courses= st.selectbox("Courses", [" java", "Dbms", "python", "web development"])
        add = st.form_submit_button("Add Courses")
        if add:
            st.session_state.expenses.append({  
                "title": title,
                "courseamount": courseamount,
                "Course": Course
            })
            st.success("Course Added!")
