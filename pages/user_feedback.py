import mysql.connector
import streamlit as st
connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="YouTube"
)
cursor=connection.cursor()
if(st.button("Back to Recommended Videos",type="primary")):
    st.switch_page("pages/video_process.py")
st.title("User Feedback Form")
st.subheader("The following form will help us to improve user experience")
if "current_user" not in st.session_state:
    st.session_state.current_user=None
if st.session_state.current_user is not None:
    UserName,Password=st.session_state.current_user
    useful=st.radio(
        "Was this video helpful?",
        ["Yes","No"],width=300
    )
    rating=st.selectbox(
        "How much do you rate out of 5?",
        ["1","2","3","4","5"],width=300
    )
    suggestion=st.text_area("Provide Your Suggestion(if any):")
    if(st.button("Submit",type="primary")):
        sql="""
        UPDATE UserProfile
        SET VideoUseful=%s, 
        `Rating(Out of 5)`=%s,
        Suggestions=%s
        WHERE UserName=%s
    """
        cursor.execute(sql,(useful,rating,suggestion,UserName))
        connection.commit()
        st.success("Thanks for Your Feedback...!!")
else:
    st.error("Please login first..!")
