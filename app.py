import streamlit as st
import pandas as pd
import random

# ------------------------
# Page Config
# ------------------------
st.set_page_config(
    page_title="Student Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ------------------------
# Custom CSS (for beauty)
# ------------------------
st.markdown("""
<style>
.main {
    background: linear-gradient(135deg,#eef2ff,#ffffff);
}

.stMetric {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}

h1, h2, h3 {
    color: #2b5876;
}
</style>
""", unsafe_allow_html=True)


# ------------------------
# Sidebar
# ------------------------
st.sidebar.title("📚 Menu")
choice = st.sidebar.radio(
    "Navigate",
    ["Dashboard", "Add Student", "Upload CSV"]
)


# ------------------------
# Dashboard Page
# ------------------------
if choice == "Dashboard":

    st.title("📊 Student Performance Dashboard")

    # sample data
    data = pd.DataFrame({
        "Maths": [random.randint(50,100) for _ in range(10)],
        "Science": [random.randint(50,100) for _ in range(10)],
        "English": [random.randint(50,100) for _ in range(10)]
    })

    avg = data.mean()

    # Metric Cards
    c1, c2, c3 = st.columns(3)

    c1.metric("📘 Avg Maths", f"{avg['Maths']:.1f}")
    c2.metric("🧪 Avg Science", f"{avg['Science']:.1f}")
    c3.metric("📗 Avg English", f"{avg['English']:.1f}")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📈 Line Chart")
        st.line_chart(data)

    with col2:
        st.subheader("📊 Bar Chart")
        st.bar_chart(data.mean())


# ------------------------
# Add Student Page
# ------------------------
elif choice == "Add Student":

    st.title("➕ Add Student Record")

    name = st.text_input("Name")
    maths = st.slider("Maths", 0, 100)
    science = st.slider("Science", 0, 100)
    english = st.slider("English", 0, 100)

    if st.button("Save Record"):
        avg = (maths + science + english) / 3
        st.success(f"{name}'s Average = {avg:.2f}")


# ------------------------
# Upload CSV Page
# ------------------------
elif choice == "Upload CSV":

    st.title("📂 Upload Student CSV")

    file = st.file_uploader("Upload CSV", type=["csv"])

    if file:
        df = pd.read_csv(file)

        st.dataframe(df, use_container_width=True)

        st.subheader("Statistics")
        st.write(df.describe())

        st.subheader("Visualization")
        st.area_chart(df.select_dtypes(include="number"))