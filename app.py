import streamlit as st
import pandas as pd
import os

FILE = "tasks.csv"

st.set_page_config(page_title="Student Task Manager", page_icon="📋", layout="wide")

st.title("📋 Student Task Management System")

# Create CSV if it doesn't exist
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["Task ID","Task Title","Priority","Status"])
    df.to_csv(FILE,index=False)

df = pd.read_csv(FILE)

menu = st.sidebar.selectbox(
    "Menu",
    ["View Tasks","Add Task","Update Status","Delete Task","Search Task"]
)

if menu=="View Tasks":

    st.subheader("All Tasks")

    st.dataframe(df,use_container_width=True)

    st.metric("Total Tasks",len(df))

elif menu=="Add Task":

    st.subheader("Add Task")

    task_id = st.number_input("Task ID",1,10000,1)

    title = st.text_input("Task Title")

    priority = st.selectbox(
        "Priority",
        ["High","Medium","Low"]
    )

    if st.button("Add Task"):

        new = pd.DataFrame({
            "Task ID":[task_id],
            "Task Title":[title],
            "Priority":[priority],
            "Status":["Pending"]
        })

        df = pd.concat([df,new],ignore_index=True)

        df.to_csv(FILE,index=False)

        st.success("Task Added Successfully")

elif menu=="Update Status":

    st.subheader("Update Task")

    ids = df["Task ID"].tolist()

    task = st.selectbox("Select Task",ids)

    status = st.selectbox(
        "Status",
        ["Pending","Completed"]
    )

    if st.button("Update"):

        df.loc[df["Task ID"]==task,"Status"]=status

        df.to_csv(FILE,index=False)

        st.success("Updated Successfully")

elif menu=="Delete Task":

    st.subheader("Delete Task")

    ids = df["Task ID"].tolist()

    task = st.selectbox("Select Task",ids)

    if st.button("Delete"):

        df = df[df["Task ID"]!=task]

        df.to_csv(FILE,index=False)

        st.success("Task Deleted")

elif menu=="Search Task":

    st.subheader("Search")

    text = st.text_input("Enter Task Title")

    if text:

        result = df[df["Task Title"].str.contains(text,case=False,na=False)]

        st.dataframe(result,use_container_width=True)

st.sidebar.download_button(
    "Download CSV",
    df.to_csv(index=False),
    "tasks.csv",
    "text/csv"
)