print("\n===== ML IDEA GENERATOR =====\n")

ml_ideas = {
    "College Attendance Predictor": {
        "Input": "Attendance %, Assignment Scores, Internal Marks",
        "Output": "Predicted Final Grade"
    },

    "Healthcare Disease Predictor": {
        "Input": "Age, Blood Pressure, Sugar Level, Symptoms",
        "Output": "Disease Risk Prediction"
    },

    "Shopping Recommendation System": {
        "Input": "Purchase History, Browsing Behavior",
        "Output": "Recommended Products"
    },

    "Student Performance Analyzer": {
        "Input": "Study Hours, Attendance, Assignment Scores",
        "Output": "Expected Exam Marks"
    }
}

for project, details in ml_ideas.items():
    print(f"Problem: {project}")
    print(f"Input  : {details['Input']}")
    print(f"Output : {details['Output']}")
    print("-" * 50)