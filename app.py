import streamlit as st
import pandas as pd
from database import Database
from datetime import datetime

db = Database()

st.set_page_config(page_title="VSMS", layout="wide")

# ---------- SESSION ----------
if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

# ---------- SERVICE MENU ----------
SERVICE_MENU = {
    "Car Wash": 200,
    "Engine Tune-Up": 1500,
    "Oil Change": 800,
    "Brake Check": 500,
    "Wheel Alignment": 700,
    "Full Service": 3000
}

# ---------- SIDEBAR ----------
st.sidebar.title("🚗 VSMS")
role = st.sidebar.radio("Select Role", ["User", "Admin"])

# =====================================================
# ================= USER PANEL =========================
# =====================================================
if role == "User":
    st.title("🚗 Service & Billing")

    st.subheader("👤 Customer Details")
    name = st.text_input("Name")
    phone = st.text_input("Phone")
    email = st.text_input("Email")

    st.subheader("🚘 Vehicle Details")
    make = st.text_input("Make")
    model = st.text_input("Model")
    year = st.number_input("Year", 1980, 2026)
    reg = st.text_input("Registration")

    st.subheader("🧰 Select Services")
    selected_services = st.multiselect("Services", list(SERVICE_MENU.keys()))

    total_cost = sum([SERVICE_MENU[s] for s in selected_services])
    st.markdown(f"### 💰 Total: ₹ {total_cost}")

    if st.button("Generate Bill"):
        if name and phone and reg and selected_services:
            cid = db.add_customer(name, phone, email)
            vid = db.add_vehicle(cid, make, model, year, reg)
            desc = ", ".join(selected_services)
            sid = db.add_service(vid, desc, total_cost)

            st.success("✅ Bill Generated!")

            bill = f"""
SERVICE ID: {sid}
Customer: {name}
Phone: {phone}
Vehicle: {make} {model} ({reg})
Services: {desc}
Total: ₹ {total_cost}
Date: {datetime.now().strftime("%Y-%m-%d %H:%M")}
"""

            st.text_area("Invoice", bill, height=250)
            st.download_button("Download Bill", bill, f"bill_{sid}.txt")

        else:
            st.error("Fill all required fields")

# =====================================================
# ================= ADMIN LOGIN ========================
# =====================================================
elif role == "Admin":

    if not st.session_state.admin_logged_in:
        st.title("🔐 Admin Login")

        user = st.text_input("Username")
        pwd = st.text_input("Password", type="password")

        if st.button("Login"):
            if user == "admin" and pwd == "1234":
                st.session_state.admin_logged_in = True
                st.success("Login Successful")
                st.rerun()
            else:
                st.error("Invalid Login")

        st.stop()

    # ---------- ADMIN PANEL ----------
    st.sidebar.subheader("Admin Menu")
    menu = st.sidebar.radio("Go to", [
        "Dashboard",
        "Customers",
        "Vehicles",
        "Services",
        "Update Status",
        "Logout"
    ])

    # ---------- DASHBOARD ----------
    if menu == "Dashboard":
        st.title("📊 Dashboard")

        customers = db.get_customers()
        vehicles = db.get_vehicles()
        services = db.get_services()

        col1, col2, col3 = st.columns(3)
        col1.metric("Customers", len(customers))
        col2.metric("Vehicles", len(vehicles))
        col3.metric("Services", len(services))

        # ---------- REVENUE FIX ----------
        st.subheader("📊 Revenue Overview")

        df = pd.DataFrame(services, columns=[
            "ID", "Vehicle", "Date", "Desc", "Cost", "Status"
        ])

        if not df.empty:
            df["Date"] = pd.to_datetime(df["Date"])

            # Total revenue
            total_revenue = df["Cost"].sum()

            # Today's revenue
            today = datetime.now().date()
            today_revenue = df[df["Date"].dt.date == today]["Cost"].sum()

            colA, colB = st.columns(2)
            colA.metric("💰 Total Revenue", f"₹ {total_revenue}")
            colB.metric("📅 Today's Revenue", f"₹ {today_revenue}")

            # ---------- CLEAN GRAPH ----------
            st.subheader("📈 Daily Revenue Trend")

            df = df.sort_values("Date")
            daily = df.groupby(df["Date"].dt.date)["Cost"].sum().reset_index()
            daily.columns = ["Date", "Revenue"]

            st.line_chart(daily.set_index("Date"))

    # ---------- CUSTOMERS ----------
    elif menu == "Customers":
        st.title("👤 Customers")
        data = db.get_customers()
        df = pd.DataFrame(data, columns=["ID", "Name", "Phone", "Email"])
        st.dataframe(df, use_container_width=True)

    # ---------- VEHICLES ----------
    elif menu == "Vehicles":
        st.title("🚗 Vehicles")
        data = db.get_vehicles()
        df = pd.DataFrame(data, columns=["ID", "Customer", "Make", "Model", "Year", "Reg"])
        st.dataframe(df, use_container_width=True)

    # ---------- SERVICES ----------
    elif menu == "Services":
        st.title("🛠 Services")

        data = db.get_services()
        df = pd.DataFrame(data, columns=["ID", "Vehicle", "Date", "Desc", "Cost", "Status"])

        def color(val):
            if val == "Completed":
                return "background-color: lightgreen"
            elif val == "Pending":
                return "background-color: orange"
            elif val == "In Progress":
                return "background-color: lightblue"
            return ""

        st.dataframe(df.style.applymap(color, subset=["Status"]), use_container_width=True)

    # ---------- UPDATE STATUS ----------
    elif menu == "Update Status":
        st.title("🔄 Update Status")

        services = db.get_services()
        service_dict = {f"Service {s[0]}": s[0] for s in services}

        selected = st.selectbox("Select Service", list(service_dict.keys()))
        sid = service_dict[selected]

        status = st.selectbox("Status", ["Pending", "In Progress", "Completed"])

        if st.button("Update"):
            db.update_service_status(sid, status)
            st.success("Updated")

    # ---------- LOGOUT ----------
    elif menu == "Logout":
        st.session_state.admin_logged_in = False
        st.success("Logged out")
        st.rerun()