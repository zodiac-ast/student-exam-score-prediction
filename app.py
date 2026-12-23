
import streamlit as st
import joblib
import pandas as pd
from pathlib import Path


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Performance AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F3F6FA;
    color: #243B53;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Hero header */

.hero {
    background: linear-gradient(120deg, #102A43, #1769AA);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 28px;
    box-shadow: 0 5px 18px rgba(16, 42, 67, 0.12);
}

.hero h1 {
    color: white !important;
    font-size: 36px !important;
    font-weight: 800 !important;
    margin-bottom: 10px;
}

.hero p {
    color: #DCEBFA !important;
    font-size: 16px;
    margin-bottom: 0;
}

/* Headings */

h2, h3 {
    color: #17365D !important;
}

p, label {
    color: #52677B;
}

/* Section cards */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #E1E8F0;
    border-radius: 14px;
}

/* Input labels */

.stSelectbox label,
.stNumberInput label {
    font-weight: 600 !important;
    color: #40566D !important;
}

/* Dropdowns */

.stSelectbox div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border-radius: 8px !important;
    border-color: #D9E2EC !important;
}

/* Number inputs */

.stNumberInput input {
    background-color: #FFFFFF !important;
    border-radius: 8px !important;
    border-color: #D9E2EC !important;
    color: #243B53 !important;
}

/* Buttons */

.stButton > button,
.stFormSubmitButton > button {
    background-color: #1769AA !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    min-height: 46px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #102A43 !important;
    color: white !important;
}
.stFormSubmitButton > button p {
    color: white !important;
}
/* Prediction metric */

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE6F0;
    border-radius: 14px;
    padding: 22px;
}

[data-testid="stMetricValue"] {
    color: #1769AA !important;
    font-weight: 800;
}

/* Progress bar */

.stProgress > div > div > div > div {
    background-color: #1769AA;
}

/* Divider */

hr {
    border-color: #DCE6F0;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD MODEL
# ==========================================

@st.cache_resource
def load_model():
    model_path = (
        Path(__file__).parent
        / "models"
        / "student_grade_model.pkl"
    )

    return joblib.load(model_path)


final_model = load_model()


# ==========================================
# 4. HERO HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🎓 Student Performance AI</h1>
    <p>
        Intelligent mathematics grade prediction.
        Explore student information and generate
        machine-learning-powered predictions.
    </p>
</div>
""", unsafe_allow_html=True)


st.markdown(
    "### Student Information"
)

st.caption(
    "Complete the sections below to predict the student's "
    "final mathematics examination grade."
)


# ==========================================
# 5. INPUT FORM
# ==========================================

with st.form("student_information"):

    # --------------------------------------
    # SECTION 1: ACADEMIC INFORMATION
    # --------------------------------------

    with st.container(border=True):

        st.markdown("#### 📚 1. Academic Information")

        col1, col2, col3 = st.columns(3)

        with col1:
            age = st.number_input(
                "Age",
                min_value=15,
                max_value=22,
                value=17
            )

            studytime = st.selectbox(
                "Weekly Study Time",
                [1, 2, 3, 4]
            )

        with col2:
            failures = st.selectbox(
                "Past Class Failures",
                [0, 1, 2, 3]
            )

            absences = st.number_input(
                "School Absences",
                min_value=0,
                max_value=100,
                value=0
            )

        with col3:
            traveltime = st.selectbox(
                "Travel Time",
                [1, 2, 3, 4]
            )

            higher = st.selectbox(
                "Wants Higher Education",
                ["yes", "no"]
            )


    # --------------------------------------
    # SECTION 2: PERSONAL AND FAMILY PROFILE
    # --------------------------------------

    with st.container(border=True):

        st.markdown("#### 👤 2. Personal & Family Profile")

        col1, col2, col3 = st.columns(3)

        with col1:
            school = st.selectbox(
                "School",
                ["GP", "MS"]
            )

            sex = st.selectbox(
                "Sex",
                ["F", "M"]
            )

            address = st.selectbox(
                "Home Address",
                ["U", "R"]
            )

            famsize = st.selectbox(
                "Family Size",
                ["LE3", "GT3"]
            )

        with col2:
            Pstatus = st.selectbox(
                "Parents' Cohabitation Status",
                ["T", "A"]
            )

            Medu = st.selectbox(
                "Mother's Education",
                [0, 1, 2, 3, 4]
            )

            Fedu = st.selectbox(
                "Father's Education",
                [0, 1, 2, 3, 4]
            )

            guardian = st.selectbox(
                "Guardian",
                ["mother", "father", "other"]
            )

        with col3:
            Mjob = st.selectbox(
                "Mother's Job",
                ["teacher", "health", "services", "at_home", "other"]
            )

            Fjob = st.selectbox(
                "Father's Job",
                ["teacher", "health", "services", "at_home", "other"]
            )

            reason = st.selectbox(
                "Reason for Choosing School",
                ["home", "reputation", "course", "other"]
            )


    # --------------------------------------
    # SECTION 3: FAMILY AND SCHOOL SUPPORT
    # --------------------------------------

    with st.container(border=True):

        st.markdown("#### 🏫 3. Family & School Support")

        col1, col2, col3 = st.columns(3)

        with col1:
            schoolsup = st.selectbox(
                "Extra Educational Support",
                ["yes", "no"]
            )

            famsup = st.selectbox(
                "Family Educational Support",
                ["yes", "no"]
            )

        with col2:
            paid = st.selectbox(
                "Extra Paid Classes",
                ["yes", "no"]
            )

            activities = st.selectbox(
                "Extracurricular Activities",
                ["yes", "no"]
            )

        with col3:
            nursery = st.selectbox(
                "Attended Nursery School",
                ["yes", "no"]
            )

            internet = st.selectbox(
                "Internet Access at Home",
                ["yes", "no"]
            )


    # --------------------------------------
    # SECTION 4: LIFESTYLE AND WELLBEING
    # --------------------------------------

    with st.container(border=True):

        st.markdown("#### 🌱 4. Lifestyle & Wellbeing")

        col1, col2, col3 = st.columns(3)

        with col1:
            famrel = st.selectbox(
                "Family Relationship Quality",
                [1, 2, 3, 4, 5]
            )

            freetime = st.selectbox(
                "Free Time",
                [1, 2, 3, 4, 5]
            )

        with col2:
            goout = st.selectbox(
                "Going Out",
                [1, 2, 3, 4, 5]
            )

            health = st.selectbox(
                "Health Status",
                [1, 2, 3, 4, 5]
            )

        with col3:
            Dalc = st.selectbox(
                "Workday Alcohol Consumption",
                [1, 2, 3, 4, 5]
            )

            Walc = st.selectbox(
                "Weekend Alcohol Consumption",
                [1, 2, 3, 4, 5]
            )

            romantic = st.selectbox(
                "In a Romantic Relationship",
                ["yes", "no"]
            )


    # --------------------------------------
    # SUBMIT BUTTON
    # --------------------------------------

    st.markdown(" ")

    submitted = st.form_submit_button(
        "🔮 Predict Final Grade",
        type="primary",
        use_container_width=True
    )


# ==========================================
# 6. PREPARE INPUT DATA
# ==========================================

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

input_df = pd.DataFrame([input_data])


# ==========================================
# 7. PREDICTION RESULT
# ==========================================

if submitted:

    prediction = final_model.predict(input_df)[0]

    st.divider()

    st.markdown("### 📊 Prediction Result")

    st.success("Prediction completed successfully!")

    result_col1, result_col2 = st.columns([1, 2])

    with result_col1:

        st.metric(
            label="Predicted Final Grade",
            value=f"{prediction:.2f} / 20"
        )

    with result_col2:

        st.markdown("**Predicted Grade Progress**")

        st.progress(
            min(max(float(prediction) / 20, 0.0), 1.0)
        )

        st.caption(
            "The progress bar represents the predicted grade "
            "relative to the maximum grade of 20."
        )

    with st.expander("🔍 View Submitted Student Information"):

        st.dataframe(
            input_df,
            use_container_width=True
        )


# ==========================================
# 8. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#718096; padding:10px;">
        Student Performance AI | Built with Python,
        Scikit-learn & Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
