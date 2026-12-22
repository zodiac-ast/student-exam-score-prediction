import streamlit as st
import joblib
import pandas as pd


# Page configuration
st.set_page_config(
    page_title="Student Exam Score Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)






st.markdown("""
<style>

/* =====================================
   1. GLOBAL DESIGN
===================================== */

.stApp {
    background-color: #E3E7EB !important;
    color: #263238;
}

.block-container {
    max-width: 1350px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* =====================================
   2. HERO HEADER
===================================== */

.hero {
    background: linear-gradient(
        120deg,
        #005B60,
        #006B70,
        #087E72
    );
    padding: 35px;
    border-radius: 16px;
    margin-bottom: 30px;
    box-shadow: 0 4px 15px rgba(0, 70, 70, 0.12);
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 36px !important;
    font-weight: 800 !important;
    margin-bottom: 12px !important;
}

.hero p {
    color: #D8F3F0 !important;
    font-size: 16px !important;
}

/* =====================================
   3. HEADINGS AND TEXT
===================================== */

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #172B2D !important;
}

.stApp p,
.stApp label {
    color: #526164;
}

/* =====================================
   4. INPUT LABELS
===================================== */

.stSelectbox label,
.stNumberInput label {
    color: #526164 !important;
    font-weight: 500 !important;
}

/* =====================================
   5. ALL DROPDOWN FIELDS
===================================== */

/* Main dropdown container */
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    color: #263238 !important;
}

/* Dropdown control */
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #DDE3E7 !important;
    border-radius: 9px !important;
    min-height: 43px !important;
    color: #263238 !important;
}

/* Dropdown text */
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"] span {
    color: #263238 !important;
}

/* Dropdown arrow */
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"] svg {
    fill: #005B60 !important;
    color: #005B60 !important;
}

/* Remove dark internal backgrounds */
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"] div {
    background-color: transparent;
}

/* Keep main control white */
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
}

/* Dropdown popup */
div[data-baseweb="popover"] {
    background-color: #FFFFFF !important;
}

/* Dropdown menu */
div[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}

/* Dropdown options */
div[data-baseweb="menu"] li {
    background-color: #FFFFFF !important;
    color: #263238 !important;
}

/* Dropdown hover */
div[data-baseweb="menu"] li:hover {
    background-color: #E5F3F1 !important;
    color: #005B60 !important;
}

/* Selected option */
div[data-baseweb="menu"] li[aria-selected="true"] {
    background-color: #E5F3F1 !important;
    color: #005B60 !important;
}

/* Dropdown hover and focus */
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"]:hover > div {
    border-color: #087E72 !important;
}

.stApp [data-testid="stSelectbox"] div[data-baseweb="select"]:focus-within > div {
    border-color: #087E72 !important;
    box-shadow: 0 0 0 2px rgba(8, 126, 114, 0.12);
}

/* =====================================
   6. NUMBER INPUT FIELDS
===================================== */

.stNumberInput input {
    background-color: #FFFFFF !important;
    color: #263238 !important;
    border-radius: 9px !important;
    border-color: #DDE3E7 !important;
}

.stNumberInput > div > div {
    background-color: #FFFFFF !important;
    border-color: #DDE3E7 !important;
}

.stNumberInput button {
    background-color: #FFFFFF !important;
    color: #087E72 !important;
    border-color: #DDE3E7 !important;
}

/* =====================================
   7. BUTTONS
===================================== */

.stButton > button {
    background-color: #087E72 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px !important;
    height: 46px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button p {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background-color: #005B60 !important;
    color: #FFFFFF !important;
    border: none !important;
}

/* =====================================
   8. PREDICTION METRIC CARDS
===================================== */

[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #E1E6E9;
    box-shadow: 0 3px 10px rgba(0, 50, 50, 0.04);
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #657477 !important;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #005B60 !important;
}

/* =====================================
   9. DATAFRAME
===================================== */

[data-testid="stDataFrame"] {
    background-color: #FFFFFF !important;
    border-radius: 12px;
    border: 1px solid #E1E6E9;
}

/* =====================================
   10. SIDEBAR
===================================== */

[data-testid="stSidebar"] {
    background-color: #FFFFFF !important;
}

[data-testid="stSidebar"] * {
    color: #263238;
}

/* =====================================
   11. DIVIDERS
===================================== */

hr {
    border-color: #E1E6E9 !important;
}

/* =====================================
   12. GENERAL FOCUS EFFECT
===================================== */

.stNumberInput input:focus {
    border-color: #087E72 !important;
    box-shadow: 0 0 0 2px rgba(8, 126, 114, 0.12);
}

</style>
""", unsafe_allow_html=True)









# Load model
final_model = joblib.load("models/student_grade_model.pkl")

# Application title

st.markdown("""
<div class="hero">
    <h1>🎓 Student Performance AI</h1>
    <p>
        Intelligent mathematics grade prediction.
        Enter student information and explore
        machine-learning-powered predictions.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("#### 📊 Academic & Personal Information")
col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input("Age", min_value=15, max_value=22, value=17)

    Medu = st.selectbox("Mother's Education", [0, 1, 2, 3, 4])

    Fedu = st.selectbox("Father's Education", [0, 1, 2, 3, 4])

    traveltime = st.selectbox("Travel Time", [1, 2, 3, 4])

with col2:
    studytime = st.selectbox("Weekly Study Time", [1, 2, 3, 4])

    failures = st.selectbox("Past Class Failures", [0, 1, 2, 3])

    famrel = st.selectbox("Family Relationship Quality", [1, 2, 3, 4, 5])

    freetime = st.selectbox("Free Time", [1, 2, 3, 4, 5])

with col3:
    goout = st.selectbox("Going Out", [1, 2, 3, 4, 5])

    Dalc = st.selectbox("Workday Alcohol Consumption", [1, 2, 3, 4, 5])

    Walc = st.selectbox("Weekend Alcohol Consumption", [1, 2, 3, 4, 5])

    health = st.selectbox("Health Status", [1, 2, 3, 4, 5])

    absences = st.number_input(
        "Number of School Absences",
        min_value=0,
        max_value=100,
        value=0
    )


st.subheader("👤 Student Profile")

col1, col2, col3 = st.columns(3)

with col1:
    school = st.selectbox("School", ["GP", "MS"])

    sex = st.selectbox("Sex", ["F", "M"])

    address = st.selectbox("Home Address", ["U", "R"])

    famsize = st.selectbox("Family Size", ["LE3", "GT3"])

    Pstatus = st.selectbox("Parent's Cohabitation Status", ["T", "A"])

    Mjob = st.selectbox(
        "Mother's Job",
        ["teacher", "health", "services", "at_home", "other"]
    )

with col2:
    Fjob = st.selectbox(
        "Father's Job",
        ["teacher", "health", "services", "at_home", "other"]
    )

    reason = st.selectbox(
        "Reason for Choosing School",
        ["home", "reputation", "course", "other"]
    )

    guardian = st.selectbox(
        "Guardian",
        ["mother", "father", "other"]
    )

    schoolsup = st.selectbox("Extra Educational Support", ["yes", "no"])

    famsup = st.selectbox("Family Educational Support", ["yes", "no"])

    paid = st.selectbox("Extra Paid Classes", ["yes", "no"])

with col3:
    activities = st.selectbox("Extracurricular Activities", ["yes", "no"])

    nursery = st.selectbox("Attended Nursery School", ["yes", "no"])

    higher = st.selectbox("Wants Higher Education", ["yes", "no"])

    internet = st.selectbox("Internet Access at Home", ["yes", "no"])

    romantic = st.selectbox("In a Romantic Relationship", ["yes", "no"])


# Combine all inputs into a dictionary
input_data = {
    "school": school,
    "sex": sex,
    "age": age,
    "address": address,
    "famsize": famsize,
    "Pstatus": Pstatus,
    "Medu": Medu,
    "Fedu": Fedu,
    "Mjob": Mjob,
    "Fjob": Fjob,
    "reason": reason,
    "guardian": guardian,
    "traveltime": traveltime,
    "studytime": studytime,
    "failures": failures,
    "schoolsup": schoolsup,
    "famsup": famsup,
    "paid": paid,
    "activities": activities,
    "nursery": nursery,
    "higher": higher,
    "internet": internet,
    "romantic": romantic,
    "famrel": famrel,
    "freetime": freetime,
    "goout": goout,
    "Dalc": Dalc,
    "Walc": Walc,
    "health": health,
    "absences": absences
}

# Convert dictionary into a DataFrame
input_df = pd.DataFrame([input_data])

st.write("Input Data Preview")
st.dataframe(input_df)

# prediction button
st.divider()

st.subheader("🔮 Predict Final Exam Score")

if st.button("Predict Student Grade", type="primary"):

    # Make prediction
    prediction = final_model.predict(input_df)[0]

    # Display result
    st.success("Prediction completed!")

    st.metric(
        label="Predicted Final Grade",
        value=f"{prediction:.2f} / 20"
    )

