import streamlit as st
import pandas as pd
import os
from datetime import datetime

# Page ki setting
st.set_page_config(page_title="Salon Online Booking", page_icon="✂️")

# Salon ka Naam aur Header
st.title("✂️ Hamare Salon Mein Swagat Hai!")
st.write("Ghar baithe apna pasandida time slot book karein.")

# Booking Form
with st.form("booking_form"):
    customer_name = st.text_input("Aapka Naam*")
    phone_number = st.text_input("Mobile Number (WhatsApp)*")
    
    # Services ki list (Aap apne hisaab se badal sakte hain)
    service = st.selectbox(
        "Kaunsi Service Chahiye?",
        ["Haircut", "Beard Trim & Styling", "Hair Spa", "Facial & Cleanup", "Hair Color"]
    )
    
    # Date aur Time Slot
    booking_date = st.date_input("Date Chunein", min_value=datetime.today())
    time_slot = st.selectbox(
        "Time Slot Chunein",
        ["08:00 AM", "09:00 AM", "10:00 AM", "11:00 AM", "12:00 PM", "01:00 PM", "02:00 PM"]
    )
    
    submit_button = st.form_submit_button("Slot Book Karein ✅")

# Jab customer button dabayega
if submit_button:
    if customer_name and phone_number:
        # Data ko ek table format mein taiyaar karna
        new_booking = pd.DataFrame({
            "Name": [customer_name],
            "Phone": [phone_number],
            "Service": [service],
            "Date": [str(booking_date)],
            "Time": [time_slot]
        })
        
        # Data ko CSV (Excel) file mein save karna
        file_name = "bookings.csv"
        if os.path.exists(file_name):
            new_booking.to_csv(file_name, mode='a', header=False, index=False)
        else:
            new_booking.to_csv(file_name, mode='w', header=True, index=False)
            
        st.success(f"Shukriya {customer_name}! Aapka {service} ka slot ({booking_date} ko {time_slot}) book ho gaya hai.")
    else:
        st.error("Kripya apna Naam aur Mobile Number zaroor bharein!")

# Salon Owner ke liye Bookings dekhne ka section
st.divider()
st.subheader("📋 Aaj ki Bookings (Sirf Salon ke liye)")
if os.path.exists("bookings.csv"):
    df = pd.read_csv("bookings.csv")
    st.dataframe(df)
else:
    st.info("Abhi tak koi booking nahi aayi hai.")