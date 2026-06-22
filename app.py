import streamlit as st
from planner import prioritize_subjects
from scheduler import create_schedule
from reviewer import review_schedule

st.title("📚 Smart Study Planner Agent")

st.write("Enter subjects and days remaining until the exam.")

num = st.number_input(
    "Number of subjects", min_value=1, max_value=10, value=3
)

subjects = []

for i in range(num):
    name = st.text_input(f"Subject {i+1} Name", key=f"name{i}")
    days = st.number_input(
        f"Days Left for {i+1}",
        min_value=1,
        value=5,
        key=f"days{i}"
    )
    if name:
        subjects.append({"subject": name, "days_left": days})

hours = st.number_input(
    "Available Study Hours",
    min_value=1,
    max_value=12,
    value=6
)

if st.button("Generate Study Plan"):
    ordered = prioritize_subjects(subjects)
    schedule = create_schedule(ordered, hours)
    feedback = review_schedule(schedule)

    st.subheader("Today's Schedule")

    for item in schedule:
        st.write(f"• {item}")

    st.subheader("Reviewer Feedback")
    for f in feedback:
        st.write(f"✅ {f}")