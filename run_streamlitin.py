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
    ["My CV", "Game Section"]
)

# =========================
# CV Section
if menu == "My CV":

    # Title on separate lines and centered
    st.markdown(
        """
        <h1 style='text-align: center; margin-bottom:0;'>CV </h1>
        <h1 style='text-align: center; margin-bottom:0;'>OF</h1>
        <h1 style='text-align: center; margin:0;'>Mnoneleli Ntsikeni</h1>
        
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")
    
    st.header("🎓 Education")
    st.markdown("""
    **University of Fort Hare, Alice Campus, South Africa**  
    - Bachelor of Science in Mathematics and Computer Science  
    - Academic focus: Data Science, Artificial Intelligence, Cybersecurity
    """)

    st.header("💼 Skills")
    st.markdown("""
    - Programming: Python, Java, C++  
    - Web Development: HTML, CSS, JavaScript  
    - Data Science: Pandas, NumPy, Matplotlib, Plotly  
    - AI & ML: Scikit-learn, TensorFlow, PyTorch  
    - Databases: SQL, MongoDB  
    - Problem-solving, analytical thinking, and teamwork
    """)

    st.header("📄 Projects")
    st.markdown("""
    - **Data Analysis Project:** Analyzed large datasets to generate actionable insights using Python and Pandas.  
    - **Machine Learning Project:** Built predictive models for classification tasks using Scikit-learn.  
    - **Web App Project:** Developed a Streamlit dashboard for interactive data visualization.  
    """)

    st.header("🏆 Achievements & Interests")
    st.markdown("""
    - Strong interest in AI, Data Science, and Cybersecurity  
    - Passionate about research, innovation, and tech for societal impact  
    - Member of coding clubs and hackathons participation
    """)

# =========================
# Game Section
# =========================
elif menu == "Game Section":
    st.title("🎮 Number Guess Game")
    
    st.markdown(
        "Welcome to the game! Enter your name, and let's see if you can pick the winning number."
    )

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

    st.session_state.user_name = st.text_input("Enter your name to play:")

    if st.session_state.user_name:
        st.markdown(f"### Hey {st.session_state.user_name}! 👋")
        
        # Ask if they want to play
        play_choice = st.radio("Do you want to play the Number Guess Game?", ["No", "Yes"])
        
        if play_choice == "Yes":
            st.markdown(
                "Enter a number between 1 and 50. Guess the number to win the prize!"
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
                st.text_input("SWIFT/BIC Code", key="swift_code")
                st.button("Submit")
                st.info("Thank you! Your prize will be processed.")

        else:
            st.info("No worries! Come back when you want to play.")

