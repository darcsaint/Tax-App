import streamlit as st
import time

# --- 1. App Configuration (The Title) ---
st.set_page_config(page_title="TaxEase Nigeria", layout="centered")

# --- 2. The Sidebar (Navigation) ---
st.sidebar.title("TaxEase 🇳🇬")
st.sidebar.success("Prototype Mode: Investor Demo")
page = st.sidebar.radio("Navigate:", ["Exemption Checker", "One-Click Filing"])

# --- PAGE 1: THE CHECKER ---
if page == "Exemption Checker":
    st.title("🛡️ Am I Exempt?")
    st.write("Instant verification based on Nigeria Finance Act 2026.")
    
    # The Input Box
    turnover = st.number_input("Enter your 2026 Annual Turnover (₦):", value=45000000, step=1000000)
    
    st.divider()
    
    # The Logic (The "Brain")
    threshold = 100000000 # 100 Million Naira
    
    if turnover < threshold:
        # Scenario A: Small Business
        st.success(f"✅ **EXEMPT!** Your turnover is ₦{turnover:,.0f}")
        st.info("You fall under the 'Small Company' category. You pay **₦0.00** Company Income Tax.")
        st.write("Next Step: File a Zero Return to get your TCC.")
        
    else:
        # Scenario B: Big Business
        st.error(f"⚠️ **LIABLE!** Your turnover is ₦{turnover:,.0f}")
        tax_estimate = turnover * 0.25
        st.warning(f"You have crossed the 100m threshold. Estimated Liability: **₦{tax_estimate:,.0f}**")

# --- PAGE 2: THE FILING DEMO ---
elif page == "One-Click Filing":
    st.title("📂 Auto-File Zero Return")
    st.write("We have detected your turnover is under ₦100m. Ready to file?")
    
    # Fake User Data Display
    st.json({
        "Business Name": "Chinedu Spare Parts Ltd",
        "TIN": "23948572-0001",
        "Total Inflow": "₦45,000,000",
        "Tax Due": "₦0.00"
    })
    
    # The "Magic Button"
    if st.button("🚀 Submit to NRS Portal Now"):
        with st.spinner("Connecting to Government Server..."):
            time.sleep(3) # Waits for 3 seconds to look real
        st.balloons() # Release balloons animation
        st.success("SUCCESS! Your Tax Clearance Certificate (TCC) has been emailed to you.")
        st.write("Reference ID: #TAX-2026-XYZ-99")
