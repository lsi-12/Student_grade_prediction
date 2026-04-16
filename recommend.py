import pandas as pd
import numpy as np
import random

# ✅ LOAD DATASET (VERY IMPORTANT)
data = pd.read_csv("data/student_data.csv")


# 🎯 PREDICT GRADE (SMART LOGIC)
def predict_grade(student_id, course, semester):

    student_data = data[data["student_id"] == student_id]

    if student_data.empty:
        return random.randint(50, 70)

    avg_score = student_data["grade"].mean()

    # Course difficulty (different modules)
    course_weight = {
        "Math": 1.0,
        "DSA": 1.1,
        "DBMS": 1.05,
        "OS": 1.08,
        "AI": 1.15,
        "ML": 1.2
    }

    avg_score *= course_weight.get(course, 1)

    # Semester effect
    avg_score -= (semester * 0.5)

    # 🔥 RANDOM VARIATION (MAIN FIX)
    variation = random.randint(-10, 10)
    avg_score += variation

    return max(40, min(int(avg_score), 100))
    
# Convert score to grade
def grade_label(score):
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B+"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C"
    else:
        return "Fail"


# Risk level (Early Warning System)
def risk_level(score):
    if score >= 80:
        return "Low Risk"
    elif score >= 60:
        return "Medium Risk"
    else:
        return "High Risk"


# Course recommendation
def recommend_courses(completed):
    all_courses = ["Math", "DSA", "DBMS", "OS", "AI", "ML"]

    return [c for c in all_courses if c not in completed][:3]
import random   # add at top if not already

def recommend_courses(completed):
    all_courses = ["Math", "DSA", "DBMS", "OS", "AI", "ML"]

    remaining = [c for c in all_courses if c not in completed]

    return random.sample(remaining, min(3, len(remaining)))