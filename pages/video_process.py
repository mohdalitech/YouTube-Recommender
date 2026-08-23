import mysql.connector
import streamlit as st
connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="YouTube"
)
col1,col2=st.columns([4,1])
cursor=connection.cursor()
if(st.button("Back to Home Page",type="primary")):
    st.switch_page("Youtube_Recommend.py")
st.title("Video Recommendation")
topic=st.selectbox(
    "Select Your Subject",
    ["Python","DAA","DBMS","WT","MLT"],width=300
)
level=st.selectbox(
    "Choose Your Level",
    ["Beginner","Intermediate","Advanced"],width=300
)
max_duration=st.number_input("Enter max duration:",width=300)
if(st.button("Submit",type="primary")):
    st.title("Useful Videos Worth Watching...!!")
    sql="""
    SELECT Title,Duration,URL FROM Videos
    WHERE Topic=%s
    AND Level=%s
    AND Duration<=%s
"""
    cursor.execute(sql,(topic,level,max_duration))
    data1=cursor.fetchall()
    if(data1):
        for video in data1:
            st.subheader(f"Title : {video[0]}")
            st.write(f"Duration : {video[1]} minutes")
            st.video(video[2])
    else:
        sql="""
        SELECT Title,Duration,URL FROM Videos
        WHERE Topic=%s 
        AND Level=%s
"""
        cursor.execute(sql,(topic,level))
        data2=cursor.fetchall()
        if(data2):
            for video in data2:
                st.subheader(f"Title : {video[0]}")
                st.write(f"Duration : {video[1]} minutes")
                st.video(video[2])
        else:
            sql="""
            SELECT Title,Duration,URL FROM Videos
            WHERE Topic=%s
"""
            cursor.execute(sql,(topic,))
            data3=cursor.fetchall()
            if(data3):
                for video in data3:
                    st.subheader(f"Title : {video[0]}")
                    st.write(f"Duration : {video[1]} minutes")
                    st.video(video[2])
            else:
                st.error("No match found..Try again later..!!")
st.subheader("How was your experience with YouTube Recommender?")
st.write("Provide Your Feedback")
if(st.button("Submit Your Feedback",type="primary")):
    st.switch_page("pages/user_feedback.py")
