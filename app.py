import streamlit as st
from bank import Bank

# Create Bank Object
bank = Bank()

# ---------------- Page Config ---------------- #

st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 Bank Management System")
st.markdown("### Simple Banking Application using Python & Streamlit")

st.divider()

# ---------------- Sidebar ---------------- #

menu = st.sidebar.selectbox(
    "Select Operation",
    (
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Show Details",
        "Update Details",
        "Delete Account"
    )
)

# =====================================================
# CREATE ACCOUNT
# =====================================================

if menu == "Create Account":

    st.header("Create New Account")

    name = st.text_input("Full Name")

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        step=1
    )

    email = st.text_input("Email")

    pin = st.text_input(
        "4 Digit PIN",
        type="password",
        max_chars=4
    )

    if st.button("Create Account"):

        if not name or not email or not pin:

            st.error("Please fill all fields.")

        else:

            success, message = bank.create_account(
                name,
                age,
                email,
                pin
            )

            if success:

                st.success("Account Created Successfully 🎉")
                st.info(f"Your Account Number is : **{message}**")
                st.warning("Please save your Account Number.")

            else:

                st.error(message)

# =====================================================
# DEPOSIT
# =====================================================

elif menu == "Deposit Money":

    st.header("Deposit Money")

    account = st.text_input("Account Number")

    pin = st.text_input(
        "PIN",
        type="password"
    )

    amount = st.number_input(
        "Amount",
        min_value=1
    )

    if st.button("Deposit"):

        success, message = bank.deposit_money(
            account,
            pin,
            amount
        )

        if success:
            st.success(message)
        else:
            st.error(message)

# =====================================================
# WITHDRAW
# =====================================================

elif menu == "Withdraw Money":

    st.header("Withdraw Money")

    account = st.text_input("Account Number")

    pin = st.text_input(
        "PIN",
        type="password"
    )

    amount = st.number_input(
        "Amount",
        min_value=1
    )

    if st.button("Withdraw"):

        success, message = bank.withdraw_money(
            account,
            pin,
            amount
        )

        if success:
            st.success(message)
        else:
            st.error(message)

# =====================================================
# SHOW DETAILS
# =====================================================

elif menu == "Show Details":

    st.header("Account Details")

    account = st.text_input("Account Number")

    pin = st.text_input(
        "PIN",
        type="password"
    )

    if st.button("Show Details"):

        success, message = bank.show_details(
            account,
            pin
        )

        if success:

            st.success("Account Found")

            st.write("### Customer Information")

            st.write(f"**Name :** {message['Name']}")
            st.write(f"**Age :** {message['Age']}")
            st.write(f"**Email :** {message['Email']}")
            st.write(f"**Account Number :** {message['Account Number']}")
            st.write(f"**Balance : ₹{message['Balance']}")

        else:

            st.error(message)

# =====================================================
# UPDATE
# =====================================================

elif menu == "Update Details":

    st.header("Update Details")

    account = st.text_input("Account Number")

    pin = st.text_input(
        "Current PIN",
        type="password"
    )

    new_name = st.text_input("New Name")

    new_email = st.text_input("New Email")

    new_pin = st.text_input(
        "New PIN",
        type="password"
    )

    if st.button("Update"):

        success, message = bank.update_details(
            account,
            pin,
            new_name,
            new_email,
            new_pin
        )

        if success:
            st.success(message)
        else:
            st.error(message)

# =====================================================
# DELETE
# =====================================================

elif menu == "Delete Account":

    st.header("Delete Account")

    account = st.text_input("Account Number")

    pin = st.text_input(
        "PIN",
        type="password"
    )

    confirm = st.checkbox(
        "I understand this action cannot be undone."
    )

    if st.button("Delete Account"):

        if not confirm:

            st.warning("Please confirm first.")

        else:

            success, message = bank.delete_account(
                account,
                pin
            )

            if success:
                st.success(message)
            else:
                st.error(message)

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption("Made with ❤️ using Python & Streamlit")