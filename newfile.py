import streamlit as st
import pandas as pd
from jobspy import scrape_jobs

# --- SET YOUR NICHE HERE ---
MY_NICHE = "Cybersecurity"  # Change to "Renewable Energy" or "AI"
STRIPE_FEATURED_LINK = "https://buy.stripe.com/your_featured_link"
STRIPE_RESUME_LINK = "https://buy.stripe.com/your_service_link"

st.set_page_config(page_title="Elite Jobs", page_icon="💰")

# --- 1. THE AUTOMATED DATA ENGINE ---
@st.cache_data(ttl=3600) # Only scrapes once per hour to save battery/data
def fetch_jobs():
    try:
        return scrape_jobs(
            site_name=["indeed", "linkedin"],
            search_term=MY_NICHE,
            location="Remote",
            results_wanted=10,
            hours_old=24
        )
    except:
        return pd.DataFrame()

# --- 2. THE APP INTERFACE ---
st.title(f"🏆 {MY_NICHE} Job Board")

# FEATURE 3: ADVERTISING
st.sidebar.markdown("### 📢 AD: Get Certified")
st.sidebar.write("Get your Security+ cert in 30 days! [Link](https://google.com)")

# FEATURE 2: IN-APP PURCHASES (Recruiters)
st.sidebar.divider()
st.sidebar.header("For Employers")
st.sidebar.markdown(f"[🌟 Feature Your Job ($49)]({STRIPE_FEATURED_LINK})")

# FEATURE 4: TRANSACTION FEES (Service)
st.sidebar.divider()
st.sidebar.header("For Job Seekers")
st.sidebar.markdown(f"[📄 Get a Resume Audit ($50)]({STRIPE_RESUME_LINK})")

# --- 3. THE LIVE FEED ---
jobs_df = fetch_jobs()

if not jobs_df.empty:
    for _, row in jobs_df.iterrows():
        with st.container():
            c1, c2 = st.columns([3, 1])
            with c1:
                st.subheader(row['title'])
                st.write(f"🏢 {row['company']} | 📍 {row['location']}")
            with c2:
                st.link_button("Apply Now", row['job_url'])
            st.divider()
else:
    st.warning("Searching for new roles... Check back in 5 mins!")
