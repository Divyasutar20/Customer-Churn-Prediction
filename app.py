import streamlit as st
import pandas as pd
import pickle
import plotly.express as px

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="Customer Churn Dashboard",
    page_icon="📊",
    layout="wide"
)

# =========================
# LOAD MODEL
# =========================
model = pickle.load(open('model/churn_model.pkl', 'rb'))

# =========================
# CUSTOM CSS
# =========================
st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.stButton>button {
    background-color: #00BFFF;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 18px;
    border: none;
}

.stButton>button:hover {
    background-color: #009ACD;
    color: white;
}

[data-testid="metric-container"] {
    background-color: #1F2937;
    border-radius: 15px;
    padding: 15px;
    text-align: center;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.3);
}

h1, h2, h3 {
    color: #00BFFF;
}

</style>
""", unsafe_allow_html=True)

# =========================
# TITLE
# =========================
st.markdown("""
<h1 style='text-align:center;'>
📊 Customer Churn Prediction Dashboard
</h1>
""", unsafe_allow_html=True)

st.markdown("---")

# =========================
# SIDEBAR
# =========================
st.sidebar.title("📌 Navigation")
st.sidebar.info("""
Interactive Customer Churn Prediction System

Technologies Used:
- Machine Learning
- Streamlit
- Plotly
- Random Forest
""")

# =========================
# KPI METRICS
# =========================
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("👥 Total Customers", "7043")

with col2:
    st.metric("📉 Churn Rate", "26.5%")

with col3:
    st.metric("🤖 ML Model", "Random Forest")

st.markdown("---")

# =========================
# CUSTOMER INPUT SECTION
# =========================
st.subheader("📝 Enter Customer Details")

col1, col2, col3 = st.columns(3)

with col1:

    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

    SeniorCitizen = st.selectbox(
        "Senior Citizen",
        ["No", "Yes"]
    )

    Partner = st.selectbox(
        "Partner",
        ["No", "Yes"]
    )

    Dependents = st.selectbox(
        "Dependents",
        ["No", "Yes"]
    )

    PhoneService = st.selectbox(
        "Phone Service",
        ["No", "Yes"]
    )

with col2:

    tenure = st.slider(
        "Tenure (Months)",
        0,
        72
    )

    MonthlyCharges = st.slider(
        "Monthly Charges",
        0,
        150
    )

    TotalCharges = st.slider(
        "Total Charges",
        0,
        10000
    )

    MultipleLines = st.selectbox(
        "Multiple Lines",
        ["No", "Yes", "No phone service"]
    )

    InternetService = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

with col3:

    OnlineSecurity = st.selectbox(
        "Online Security",
        ["No", "Yes", "No internet service"]
    )

    OnlineBackup = st.selectbox(
        "Online Backup",
        ["No", "Yes", "No internet service"]
    )

    DeviceProtection = st.selectbox(
        "Device Protection",
        ["No", "Yes", "No internet service"]
    )

    TechSupport = st.selectbox(
        "Tech Support",
        ["No", "Yes", "No internet service"]
    )

    StreamingTV = st.selectbox(
        "Streaming TV",
        ["No", "Yes", "No internet service"]
    )

    StreamingMovies = st.selectbox(
        "Streaming Movies",
        ["No", "Yes", "No internet service"]
    )

# Additional fields
Contract = st.selectbox(
    "Contract",
    ["Month-to-month", "One year", "Two year"]
)

PaperlessBilling = st.selectbox(
    "Paperless Billing",
    ["No", "Yes"]
)

PaymentMethod = st.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer",
        "Credit card"
    ]
)

# =========================
# PREDICTION BUTTON
# =========================
if st.button("🚀 Predict Churn"):

    # =========================
    # ENCODING INPUTS
    # =========================

    gender = 1 if gender == "Male" else 0

    SeniorCitizen = 1 if SeniorCitizen == "Yes" else 0

    Partner = 1 if Partner == "Yes" else 0

    Dependents = 1 if Dependents == "Yes" else 0

    PhoneService = 1 if PhoneService == "Yes" else 0

    PaperlessBilling = 1 if PaperlessBilling == "Yes" else 0

    multiple_map = {
        "No": 0,
        "Yes": 1,
        "No phone service": 2
    }

    internet_map = {
        "DSL": 0,
        "Fiber optic": 1,
        "No": 2
    }

    service_map = {
        "No": 0,
        "Yes": 1,
        "No internet service": 2
    }

    contract_map = {
        "Month-to-month": 0,
        "One year": 1,
        "Two year": 2
    }

    payment_map = {
        "Electronic check": 0,
        "Mailed check": 1,
        "Bank transfer": 2,
        "Credit card": 3
    }

    MultipleLines = multiple_map[MultipleLines]

    InternetService = internet_map[InternetService]

    OnlineSecurity = service_map[OnlineSecurity]

    OnlineBackup = service_map[OnlineBackup]

    DeviceProtection = service_map[DeviceProtection]

    TechSupport = service_map[TechSupport]

    StreamingTV = service_map[StreamingTV]

    StreamingMovies = service_map[StreamingMovies]

    Contract = contract_map[Contract]

    PaymentMethod = payment_map[PaymentMethod]

    # =========================
    # CREATE INPUT DATAFRAME
    # =========================

    input_data = pd.DataFrame([[
        gender,
        SeniorCitizen,
        Partner,
        Dependents,
        tenure,
        PhoneService,
        MultipleLines,
        InternetService,
        OnlineSecurity,
        OnlineBackup,
        DeviceProtection,
        TechSupport,
        StreamingTV,
        StreamingMovies,
        Contract,
        PaperlessBilling,
        PaymentMethod,
        MonthlyCharges,
        TotalCharges
    ]], columns=[
        'gender',
        'SeniorCitizen',
        'Partner',
        'Dependents',
        'tenure',
        'PhoneService',
        'MultipleLines',
        'InternetService',
        'OnlineSecurity',
        'OnlineBackup',
        'DeviceProtection',
        'TechSupport',
        'StreamingTV',
        'StreamingMovies',
        'Contract',
        'PaperlessBilling',
        'PaymentMethod',
        'MonthlyCharges',
        'TotalCharges'
    ])

    # =========================
    # MODEL PREDICTION
    # =========================

    prediction = model.predict(input_data)

    probability = model.predict_proba(input_data)

    churn_prob = probability[0][1] * 100

    st.markdown("---")

    # =========================
    # RESULT DISPLAY
    # =========================

    st.subheader("📌 Prediction Result")

    st.progress(int(churn_prob))

    if prediction[0] == 1:

        st.error(
            f"⚠️ Customer likely to churn ({churn_prob:.2f}% risk)"
        )

        result = "Churn"

    else:

        st.success(
            f"✅ Customer likely to stay ({100 - churn_prob:.2f}% confidence)"
        )

        result = "Stay"

    # =========================
    # RISK CATEGORY
    # =========================

    if churn_prob < 30:
        st.success("🟢 Low Risk Customer")

    elif churn_prob < 70:
        st.warning("🟡 Medium Risk Customer")

    else:
        st.error("🔴 High Risk Customer")

    # =========================
    # GENERATED REPORT
    # =========================

    report_df = pd.DataFrame({
        "Prediction": [result],
        "Churn Risk": [f"{churn_prob:.2f}%"],
        "Tenure": [tenure],
        "Monthly Charges": [MonthlyCharges],
        "Total Charges": [TotalCharges]
    })

    st.subheader("📄 Generated Customer Report")

    st.dataframe(report_df)

    # =========================
    # DOWNLOAD REPORT
    # =========================

    csv = report_df.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="📥 Download Report",
        data=csv,
        file_name='customer_churn_report.csv',
        mime='text/csv',
    )

# =========================
# CHART
# =========================

st.markdown("---")

chart_data = pd.DataFrame({
    "Category": ["Stayed", "Churned"],
    "Customers": [5174, 1869]
})

fig = px.pie(
    chart_data,
    values="Customers",
    names="Category",
    title="📊 Customer Churn Distribution",
    hole=0.4
)

st.plotly_chart(fig, use_container_width=True)

# =========================
# FOOTER
# =========================

st.markdown("---")

st.markdown("""
<center>
<h4>
Developed with ❤️ using Streamlit, Machine Learning & Plotly
</h4>
</center>
""", unsafe_allow_html=True)