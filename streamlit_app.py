
import streamlit as st
import time
from datetime import datetime

st.set_page_config(
    page_title="PalmPay",
    page_icon="🖐️",
    layout="centered"
)

# Initialize demo data
if "balance" not in st.session_state:
    st.session_state.balance = 5000

if "verified" not in st.session_state:
    st.session_state.verified = False

if "history" not in st.session_state:
    st.session_state.history = []

st.markdown("""
<style>
.stApp {
    background-color: #f0f8f5;
}
h1 {
    color: #087f5b;
    text-align: center;
}
.scanner {
    background: #d3f9e8;
    border: 3px solid #087f5b;
    border-radius: 20px;
    padding: 25px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# Heading
st.title("🖐️ PALMPAY")
st.subheader("Contactless Palm Payment System")

st.write(
    "Make secure and easy demo payments "
    "using palm authentication."
)

st.divider()

# User details
st.header("1. User Information")

name = st.text_input("Enter Customer Name", "Anu")

st.divider()

# Palm scanner
st.header("2. Palm Scanner")

st.markdown("""
<div class="scanner">
<h1>🖐️</h1>
<h2>PALM SCANNER</h2>
<p>Place your palm near the sensor</p>
<p>Waiting for palm verification...</p>
</div>
""", unsafe_allow_html=True)

if st.button("🔍 START PALM SCANNING",
             use_container_width=True):

    with st.spinner("Scanning demo palm..."):
        time.sleep(2)

    st.session_state.verified = True
    st.success("✅ Palm verified successfully!")

# Payment
if st.session_state.verified:

    st.success(f"Welcome {name}! Identity verified.")

    st.header("3. Make Payment")

    st.metric(
        "Available Balance",
        f"₹{st.session_state.balance}"
    )

    amount = st.number_input(
        "Enter Payment Amount (₹)",
        min_value=1,
        max_value=5000,
        value=100
    )

    if st.button("💳 CONFIRM PAYMENT",
                 use_container_width=True):

        if amount <= st.session_state.balance:

            st.session_state.balance -= amount

            st.session_state.history.append({
                "Customer": name,
                "Amount": f"₹{amount}",
                "Time": datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                ),
                "Status": "Successful"
            })

            st.success("🎉 PAYMENT SUCCESSFUL!")
            st.balloons()

        else:
            st.error("Insufficient balance!")

st.divider()

# Transaction history
st.header("4. Transaction History")

if st.session_state.history:
    st.dataframe(
        st.session_state.history,
        use_container_width=True
    )
else:
    st.info("No transactions yet.")

# Footer
st.divider()
st.caption("PalmPay | College Project Prototype")
st.caption("Simulated palm authentication and payments only.")
