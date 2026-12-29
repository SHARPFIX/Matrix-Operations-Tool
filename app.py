
import streamlit as st
import numpy as np

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="MatrixLab | Matrix Calculator",
    page_icon="🔢",
    layout="wide"
)

# ================= CUSTOM CSS =================
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #172554);
    color: white;
}

.block-container {
    padding-top: 2rem;
    max-width: 1150px;
}

/* Main text */
h1, h2, h3, p, label {
    color: white !important;
}

/* Header */
.hero {
    background: linear-gradient(120deg, #2563eb, #7c3aed);
    padding: 30px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.25);
}

.hero h1 {
    font-size: 38px;
    margin-bottom: 8px;
}

.hero p {
    color: #e0e7ff !important;
    font-size: 16px;
    margin: 0;
}

/* SIDEBAR BACKGROUND */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #172554, #1e1b4b) !important;
    border-right: 1px solid #334155;
}

section[data-testid="stSidebar"] > div {
    background: transparent !important;
}

/* Sidebar text */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] div {
    color: #ffffff;
}

/* Sidebar input boxes */
section[data-testid="stSidebar"] input {
    background-color: #1e293b !important;
    color: white !important;
    border: 1px solid #475569 !important;
}

/* Sidebar number input buttons */
section[data-testid="stSidebar"] button {
    color: white !important;
}

/* Sidebar info box */
section[data-testid="stSidebar"] div[data-testid="stAlert"] {
    background-color: #263b63 !important;
    color: white !important;
}

/* Matrix cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 16px;
    padding: 18px;
}

/* Input fields */
.stNumberInput input {
    background-color: #1e293b !important;
    color: white !important;
    border: 1px solid #475569 !important;
    border-radius: 8px;
}

/* Selectbox */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #1e293b !important;
    color: white !important;
    border-color: #475569 !important;
}

/* Dropdown menu */
div[data-baseweb="popover"],
div[data-baseweb="menu"] {
    background-color: #1e293b !important;
}

div[data-baseweb="menu"] li {
    color: white !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white !important;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-size: 17px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #1d4ed8, #6d28d9);
    border: none;
}

/* Result table */
div[data-testid="stDataFrame"] {
    border: 1px solid #64748b;
    border-radius: 12px;
    overflow: hidden;
}

/* Footer */
.footer {
    text-align: center;
    color: #94a3b8;
    padding: 25px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ================= HEADER =================
st.markdown("""
<div class="hero">
    <h1>🔢 MatrixLab</h1>
    <p>Smart Matrix Operations Calculator</p>
    <p>Powered by Python, NumPy & Streamlit</p>
</div>
""", unsafe_allow_html=True)


# ================= SIDEBAR =================
with st.sidebar:

    st.title("⚙️ Settings")

    st.write("Configure your matrix dimensions.")

    rows = st.number_input(
        "Number of Rows",
        min_value=1,
        max_value=5,
        value=2,
        step=1
    )

    cols = st.number_input(
        "Number of Columns",
        min_value=1,
        max_value=5,
        value=2,
        step=1
    )

    st.divider()

    st.markdown("""
<div style="
    background-color: #263b63;
    color: #ffffff;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #475569;
    font-size: 14px;
    line-height: 1.6;
">
    💡 Enter values in Matrix A and Matrix B,
    then select an operation.
</div>
""", unsafe_allow_html=True)

# ================= MATRIX INPUT =================
st.subheader("📥 Enter Your Matrices")


def get_matrix(name, rows, cols):

    matrix = []

    for i in range(rows):

        row = []
        input_cols = st.columns(cols)

        for j in range(cols):

            with input_cols[j]:

                value = st.number_input(
                    f"R{i+1} C{j+1}",
                    value=0.0,
                    key=f"{name}_{rows}_{cols}_{i}_{j}"
                )

                row.append(value)

        matrix.append(row)

    return np.array(matrix)


col_a, col_b = st.columns(2)

with col_a:

    with st.container(border=True):

        st.markdown("### 🔵 Matrix A")

        matrix_a = get_matrix("A", rows, cols)


with col_b:

    with st.container(border=True):

        st.markdown("### 🟣 Matrix B")

        matrix_b = get_matrix("B", rows, cols)


st.divider()


# ================= OPERATION SELECTION =================
st.subheader("🧮 Choose Operation")

operation = st.selectbox(
    "Select the operation you want to perform",

    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Transpose of A",
        "Transpose of B",
        "Determinant of A",
        "Determinant of B"
    ]
)


# ================= CALCULATION =================
if st.button("🚀 Calculate Result"):

    try:

        if operation == "Addition":

            result = np.add(matrix_a, matrix_b)

        elif operation == "Subtraction":

            result = np.subtract(matrix_a, matrix_b)

        elif operation == "Multiplication":

            result = np.matmul(matrix_a, matrix_b)

        elif operation == "Transpose of A":

            result = np.transpose(matrix_a)

        elif operation == "Transpose of B":

            result = np.transpose(matrix_b)

        elif operation == "Determinant of A":

            if matrix_a.shape[0] != matrix_a.shape[1]:

                st.error("Matrix A must be square to calculate determinant.")

                st.stop()

            result = np.linalg.det(matrix_a)

        elif operation == "Determinant of B":

            if matrix_b.shape[0] != matrix_b.shape[1]:

                st.error("Matrix B must be square to calculate determinant.")

                st.stop()

            result = np.linalg.det(matrix_b)


        # ================= RESULT DISPLAY =================
        st.divider()

        st.subheader("✨ Calculation Result")

        with st.container(border=True):

            st.markdown(f"### {operation}")

            if np.isscalar(result):

                st.metric(
                    label="Calculated Value",
                    value=f"{result:.4f}"
                )

            else:

                result_df = np.round(result, 4)

                st.dataframe(
                    result_df,
                    use_container_width=True,
                    hide_index=True
                )

            st.success("Calculation completed successfully!")


    except ValueError as error:

        st.error(f"Invalid matrix dimensions: {error}")


# ================= FOOTER =================
st.markdown("""
<div style="
    background-color: #263b63;
    color: #ffffff;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #475569;
    font-size: 14px;
    line-height: 1.6;
">
    💡 Enter values in Matrix A and Matrix B,
    then select an operation.
</div>
""", unsafe_allow_html=True)