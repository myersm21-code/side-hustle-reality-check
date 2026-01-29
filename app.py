import streamlit as st

# 1. Page Configuration (SEO Optimized for Side-Hustlers & Entrepreneurs)
st.set_page_config(
    page_title="Side Hustle Reality Check | Passive Income vs. Active Labor",
    page_icon="💸",
    layout="centered",
    initial_sidebar_state="expanded",
    menu_items={
        'About': """
        ### The Side Hustle Reality Check
        Stop chasing 'Passive Income' myths. This tool translates your monthly revenue goals 
        into the actual hours of labor required to reach them, revealing your **True Hourly Rate**.
        """
    }
)

# 2. CUSTOM CSS (Dashboard Facelift)
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stNumberInput div div input { border-radius: 10px; border: 2px solid #6c5ce7; }
    .stButton button { 
        width: 100%; 
        border-radius: 25px; 
        background-color: #6c5ce7; 
        color: white; 
        font-weight: bold; 
        height: 3.5em;
        transition: 0.3s;
    }
    .stButton button:hover { background-color: #4834d4; border: none; }
    .result-card { 
        padding: 25px; 
        border-radius: 15px; 
        background-color: white; 
        border-left: 10px solid #6c5ce7;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    .big-metric {
        font-size: 36px;
        font-weight: bold;
        color: #6c5ce7;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Sidebar & Anonymous Tip Jar
with st.sidebar:
    st.image("https://img.icons8.com/clouds/200/money-bag.png", width=120)
    st.markdown("### THE NICHE DECODER")
    st.write("Decoding the 'Passive' in Passive Income.")
    st.divider()
    st.link_button("☕ Support the Decoder", "https://buymeacoffee.com/the_niche_decoder")
    st.divider()
    st.caption("v1.0 - Side Hustle Series")

# 4. Main Interface
st.title("💸 Side Hustle Reality Check")
st.markdown("### Is your 'Passive Income' actually a minimum-wage job?")

# Input Section
st.markdown("#### The Math Behind the Hustle")
col1, col2 = st.columns(2)

with col1:
    goal = st.number_input("Monthly Profit Goal ($)", min_value=1.0, value=500.0, help="After all fees and taxes.")
    setup_hours = st.number_input("One-Time Setup Hours", min_value=1.0, value=40.0, help="Hours spent creating the product/book/site before launch.")

with col2:
    maintenance_hours = st.number_input("Monthly Maintenance Hours", min_value=0.0, value=10.0, help="Ad management, social media, customer service.")
    expected_months = st.slider("Success Duration (Months)", 1, 24, 12, help="How many months will this product actually stay relevant and sell?")

# 5. Calculation Logic
# Total hours over the lifespan of the project
total_hours = setup_hours + (maintenance_hours * expected_months)
# Total revenue over the lifespan
total_profit = goal * expected_months
# True Hourly Rate
true_hourly = total_profit / total_hours

# 6. Action and Results
if st.button("📊 CALCULATE THE TRUTH"):
    st.divider()
    
    # Result Visuals
    st.markdown(f"""
    <div class="result-card">
        <p style="margin-bottom: 5px; color: #666;">Your True Effective Hourly Rate:</p>
        <div class="big-metric">${true_hourly:.2f} / hr</div>
        <p style="margin-top: 10px; color: #444;">Over the course of <b>{expected_months} months</b>, you will work <b>{total_hours} total hours</b> to earn <b>${total_profit:,.2f}</b>.</p>
    </div>
    """, unsafe_allow_html=True)

    # Contextual Comparison
    if true_hourly < 15.00:
        st.error("⚠️ REALITY CHECK: Your side hustle currently pays less than a typical entry-level retail job. You are sacrificing your free time for very low leverage.")
    elif true_hourly < 50.00:
        st.warning("🤔 MID-RANGE: This is a decent supplement, but make sure the 'Setup Time' doesn't balloon, or you'll quickly slide into low-wage territory.")
    else:
        st.success("🚀 HIGH LEVERAGE: This is a winner. You are successfully decoupling your time from your income.")

    # Breakdown Metrics
    c1, c2 = st.columns(2)
    with c1:
        st.info(f"**Work/Life Balance:** You'll spend **{maintenance_hours * 4} hours per month** just keeping this alive.")
    with c2:
        st.info(f"**Break-Even:** If you valued your time at $50/hr, this project needs to earn **${(total_hours * 50):,.2f}** just to break even.")

# 7. Final Attribution
st.divider()
st.caption("Developed by The Niche Decoder Factory. Anonymous & Professional.")
