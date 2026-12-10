import streamlit as st

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="Personal Finance Tracker",
    page_icon="💰",
    layout="centered"
)

# -----------------------------
# Initialise session state
# -----------------------------
if "users" not in st.session_state:
    st.session_state.users = {}

if "user_records" not in st.session_state:
    st.session_state.user_records = {}

if "current_user" not in st.session_state:
    st.session_state.current_user = None


# -----------------------------
# Login / Register page
# -----------------------------
if st.session_state.current_user is None:

    st.title("💰 Personal Finance Tracker")
    st.write("Please login or register to manage your finances.")

    tab1, tab2 = st.tabs(["Login", "Register"])

    # -------------------------
    # Login
    # -------------------------
    with tab1:
        st.subheader("Login")

        username = st.text_input(
            "Username",
            key="login_username"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login", use_container_width=True):

            if (
                username in st.session_state.users
                and st.session_state.users[username] == password
            ):
                st.session_state.current_user = username

                st.success(f"Welcome back, {username}!")
                st.rerun()

            else:
                st.error("Invalid username or password!")

    # -------------------------
    # Register
    # -------------------------
    with tab2:
        st.subheader("Create an Account")

        new_username = st.text_input(
            "Choose a username",
            key="register_username"
        )

        new_password = st.text_input(
            "Choose a password",
            type="password",
            key="register_password"
        )

        if st.button("Register", use_container_width=True):

            if not new_username or not new_password:
                st.error("Username and password cannot be empty!")

            elif new_username in st.session_state.users:
                st.error("Username already exists!")

            else:
                st.session_state.users[new_username] = new_password

                st.session_state.user_records[new_username] = {
                    "income": [],
                    "expense": []
                }

                st.success("Registered successfully! You can now login.")


# -----------------------------
# Logged-in page
# -----------------------------
else:

    current_user = st.session_state.current_user
    records = st.session_state.user_records[current_user]

    # Sidebar
    st.sidebar.title("💰 Finance Tracker")
    st.sidebar.write(f"Logged in as:")
    st.sidebar.success(current_user)

    if st.sidebar.button("Logout", use_container_width=True):
        st.session_state.current_user = None
        st.rerun()

    # Main title
    st.title(f"Welcome, {current_user}! 👋")

    # Navigation
    page = st.sidebar.radio(
        "Menu",
        [
            "Dashboard",
            "Record Income",
            "Record Expense",
            "Financial Summary"
        ]
    )

    # -----------------------------
    # Dashboard
    # -----------------------------
    if page == "Dashboard":

        st.header("📊 Dashboard")

        total_income = sum(
            item["amount"]
            for item in records["income"]
        )

        total_expense = sum(
            item["amount"]
            for item in records["expense"]
        )

        balance = total_income - total_expense

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Income",
                f"${total_income:.2f}"
            )

        with col2:
            st.metric(
                "Total Expenses",
                f"${total_expense:.2f}"
            )

        with col3:
            st.metric(
                "Balance",
                f"${balance:.2f}"
            )

    # -----------------------------
    # Record Income
    # -----------------------------
    elif page == "Record Income":

        st.header("💵 Record Income")

        with st.form("income_form"):

            amount = st.number_input(
                "Income Amount",
                min_value=0.01,
                step=0.01
            )

            description = st.text_input(
                "Income Description"
            )

            submitted = st.form_submit_button(
                "Add Income"
            )

            if submitted:

                if not description:
                    st.error("Please enter a description.")

                else:
                    records["income"].append({
                        "amount": amount,
                        "description": description
                    })

                    st.success(
                        f"Successfully recorded income of ${amount:.2f}!"
                    )

    # -----------------------------
    # Record Expense
    # -----------------------------
    elif page == "Record Expense":

        st.header("💸 Record Expense")

        with st.form("expense_form"):

            amount = st.number_input(
                "Expense Amount",
                min_value=0.01,
                step=0.01
            )

            description = st.text_input(
                "Expense Description"
            )

            submitted = st.form_submit_button(
                "Add Expense"
            )

            if submitted:

                if not description:
                    st.error("Please enter a description.")

                else:
                    records["expense"].append({
                        "amount": amount,
                        "description": description
                    })

                    st.success(
                        f"Successfully recorded expense of ${amount:.2f}!"
                    )

    # -----------------------------
    # Financial Summary
    # -----------------------------
    elif page == "Financial Summary":

        st.header("📋 Financial Summary")

        # Income
        st.subheader("💵 Income Records")

        if records["income"]:

            for item in records["income"]:
                st.write(
                    f"**${item['amount']:.2f}** — "
                    f"{item['description']}"
                )

        else:
            st.info("No income recorded yet.")

        # Expenses
        st.subheader("💸 Expense Records")

        if records["expense"]:

            for item in records["expense"]:
                st.write(
                    f"**${item['amount']:.2f}** — "
                    f"{item['description']}"
                )

        else:
            st.info("No expenses recorded yet.")

        # Totals
        total_income = sum(
            item["amount"]
            for item in records["income"]
        )

        total_expense = sum(
            item["amount"]
            for item in records["expense"]
        )

        balance = total_income - total_expense

        st.divider()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Income",
                f"${total_income:.2f}"
            )

        with col2:
            st.metric(
                "Total Expense",
                f"${total_expense:.2f}"
            )

        with col3:
            st.metric(
                "Net Balance",
                f"${balance:.2f}"
            )
