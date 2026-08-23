import mysql.connector
import streamlit as st
connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="YouTube"
)
cursor=connection.cursor()
col1,col2=st.columns([3,1],vertical_alignment="center")
with col1:
    st.title("YouTube Recommender")

# code for registration
st.write("Don't have an account?")
if "register" not in st.session_state:
    st.session_state.register=False
if "current_user" not in st.session_state:
    st.session_state.current_user=None
if(st.button("Register Yourself")):
    st.session_state.register=True
    st.session_state.login=False
if("register_success" not in st.session_state):
    st.session_state.register_success=False
if(st.session_state.register):
    new_username=st.text_input("Create your username:",width=300)
    new_password=st.text_input("Create your password:",width=300)
    if(st.button("Create Your Profile")):
        sql="""
        SELECT Password FROM UserProfile
        WHERE UserName=%s
    """
        cursor.execute(sql,(new_username,new_password))
        find_user=cursor.fetchone()
        if(find_user is None):
            sql="""
                    INSERT INTO UserProfile
                    VALUES(%s,%s)
                    """
            cursor.execute(sql,(
                    new_username,new_password))
            connection.commit()
            st.write("Your Profile  has been created..")
            st.session_state.register_success=True
            st.session_state.current_user=(new_username,new_password)
        else:
            st.error("Your account already exists..!")
                
# code for login(already has account)
st.write("Already have an account?")
if("login" not in st.session_state):
    st.session_state.login=False
if(st.button("Login")):
    st.session_state.login=True
    st.session_state.register=False
if(st.session_state.login):
    user_name=st.text_input("Enter your username:",width=300)
    password=st.text_input("Enter your password:",width=300)
if "login_success" not in st.session_state:
    st.session_state.login_success=False
if(st.button("Submit Your Details")):
        sql="""
        SELECT Password FROM UserProfile
        WHERE BINARY UserName=%s
        """
        cursor.execute(sql,(user_name,))
        result=cursor.fetchone()
        if(result is None):
            st.error("You don't have an account..!")
        else:
            db_pass=result[0]
            if(db_pass==password):
                st.success("Your login was success..!")
                st.session_state.login_success=True
                st.session_state.current_user=(user_name,password)      
            else:
                st.error("Incorrect password..!")
with col2:
    if st.button("Your Profile",type="primary",key="profile-button"):
        if st.session_state.current_user is not None:
            UserName,Password=st.session_state.current_user
            st.write(f"UserName : {UserName}")
            st.write(f"Password : {Password}")
if(st.session_state.login_success):
    if(st.button("Recommendation for Existing User",type="primary")):
        st.switch_page("pages/video_process.py")
if(st.session_state.register_success):
    if(st.button("Recommendation for New User",type="primary")):
        st.switch_page("pages/video_process.py")