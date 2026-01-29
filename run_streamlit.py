# -*- coding: utf-8 -*-
"""
Created on Thu Jan 29 2026

@author: LIYABONA KOMSANA
"""

import streamlit as st

# =========================
# Sidebar navigation
# =========================
st.sidebar.title("Navigation")
menu = st.sidebar.radio(
    "Go to section:",
    ["Profile", "Game Section"]
)

# =========================
# Profile Page
# =========================
if menu == "Profile":
   
    st.image("pin.JPEG", caption="My Image", use_container_width=True)
    

# =========================
# Game Section
# =========================
elif menu == "Game Section":

    # Apply background only for game section
    st.markdown(
        """
        <style>
        [data-testid="stAppViewContainer"] {
            background: linear-gradient(to bottom right, #a1c4fd, #c2e9fb);
            background-attachment: fixed;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    # Ask for user's name
    if "user_name" not in st.session_state:
        st.session_state.user_name = ""

    st.session_state.user_name = st.text_input("Enter your name to start:")

    if st.session_state.user_name:
        st.markdown(f"### Hey {st.session_state.user_name}! 👋")
        
        # Ask if they want to play
        play_choice = st.radio("Do you want to play the Number Guess Game?", ["No", "Yes"])
        
        if play_choice == "Yes":
            st.title("🎮 Number Guess Game")
            
            st.markdown(
                "Enter a number between 1 and 50. guess the number to win the prizes"
            )

            # Session state for game status
            if "game_over" not in st.session_state:
                st.session_state.game_over = False

            # User input for the number
            user_number = st.number_input("Enter your number:", min_value=1, max_value=50, step=1)

            if st.button("Submit Number"):
                if user_number < 30:
                    st.warning(f"You picked {user_number}. Play again!")
                else:
                    st.success(f"🎉 Congratulations {st.session_state.user_name}! You picked {user_number} and won 100,000!")
                    st.session_state.game_over = True

            # Ask for bank details if won
            if st.session_state.game_over:
                st.markdown("Enter your bank details to claim your prize:")
                st.text_input("Bank Name", key="bank_name")
                st.text_input("Account Holder Name", key="account_name")
                st.text_input("Account Number", key="account_number")
                
                st.button("Submit")
                st.info("Thank you! Your prize will be processed.")

        else:
            st.info("No worries! Come back when you want to play.")

