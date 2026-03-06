import streamlit as st
import pandas as pd
from auth import register,login
from bank import deposit,withdraw
from database import cursor

st.title("🏦 Smart Bank System")

if "user" not in st.session_state:
    st.session_state.user = None


menu = ["Login","Register"]

choice = st.sidebar.selectbox("Menu",menu)

# REGISTER
if choice == "Register":

    st.subheader("Create Account")

    name = st.text_input("Name")
    email = st.text_input("Email")
    pin = st.text_input("PIN",type="password")

    if st.button("Register"):
        register(name,email,pin)
        st.success("Account Created")

# LOGIN
elif choice == "Login":

    email = st.text_input("Email")
    pin = st.text_input("PIN",type="password")

    if st.button("Login"):

        user = login(email,pin)

        if user:
            st.session_state.user = email
            st.success("Login Successful")
        else:
            st.error("Invalid Credentials")


# DASHBOARD
if st.session_state.user:

    st.sidebar.success("Logged In")

    option = st.sidebar.selectbox(
        "Bank Menu",
        ["Dashboard","Deposit","Withdraw","Transactions","Logout"]
    )

    email = st.session_state.user

    # DASHBOARD
    if option == "Dashboard":

        cursor.execute("SELECT balance FROM users WHERE email=?",(email,))
        balance = cursor.fetchone()[0]

        st.metric("Current Balance", balance)

    # DEPOSIT
    elif option == "Deposit":

        amount = st.number_input("Enter Amount")

        if st.button("Deposit"):
            deposit(email,amount)
            st.success("Money Deposited")

    # WITHDRAW
    elif option == "Withdraw":

        amount = st.number_input("Enter Amount")

        if st.button("Withdraw"):

            if withdraw(email,amount):
                st.success("Money Withdrawn")
            else:
                st.error("Low Balance")

    # TRANSACTIONS
    elif option == "Transactions":

        cursor.execute(
        "SELECT type,amount FROM transactions WHERE email=?",
        (email,)
        )

        data = cursor.fetchall()

        df = pd.DataFrame(data,columns=["Type","Amount"])

        st.dataframe(df)

        st.bar_chart(df["Amount"])

    elif option == "Logout":

        st.session_state.user = None
        st.success("Logged Out")