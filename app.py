import streamlit as st
import requests

# ==========================================
# CONFIGURATION
# ==========================================

API_URL = "https://project-1-zl5s.onrender.com"

st.set_page_config(
    page_title="Medicine Management",
    page_icon="💊",
    layout="wide"
)

st.title("💊 Medicine Schedule Management")
st.write("Manage medicines using FastAPI + Streamlit")


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("Medicine Operations")

operation = st.sidebar.selectbox(
    "Choose Operation",
    [
        "View All Medicines",
        "View Medicine by ID",
        "Morning Medicines",
        "Afternoon Medicines",
        "Night Medicines",
        "Add Medicine",
        "Update Medicine",
        "Delete Medicine"
    ]
)


# ==========================================
# VIEW ALL MEDICINES
# ==========================================

if operation == "View All Medicines":

    st.header("📋 All Medicines")

    response = requests.get(f"{API_URL}/medicines/")

    if response.status_code == 200:

        medicines = response.json()

        if medicines:

            for medicine_id, medicine in medicines.items():

                st.subheader(f"Medicine ID: {medicine_id}")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.write(f"**Name:** {medicine['name']}")
                    st.write(f"**Dosage:** {medicine['dosage']}")

                with col2:
                    st.write(
                        f"**Morning:** {'Yes' if medicine['morning'] else 'No'}"
                    )
                    st.write(
                        f"**Afternoon:** {'Yes' if medicine['afternoon'] else 'No'}"
                    )

                with col3:
                    st.write(
                        f"**Night:** {'Yes' if medicine['night'] else 'No'}"
                    )

                st.divider()

        else:
            st.info("No medicines available.")

    else:
        st.error("Unable to connect to FastAPI")


# ==========================================
# VIEW MEDICINE BY ID
# ==========================================

elif operation == "View Medicine by ID":

    st.header("🔍 Search Medicine")

    medicine_id = st.number_input(
        "Enter Medicine ID",
        min_value=1,
        step=1
    )

    if st.button("Search Medicine"):

        response = requests.get(
            f"{API_URL}/medicines/{medicine_id}"
        )

        if response.status_code == 200:

            medicine = response.json()

            if "message" in medicine:
                st.warning(medicine["message"])

            else:
                st.success("Medicine found!")

                st.write(f"**Name:** {medicine['name']}")
                st.write(f"**Dosage:** {medicine['dosage']}")
                st.write(
                    f"**Morning:** {'Yes' if medicine['morning'] else 'No'}"
                )
                st.write(
                    f"**Afternoon:** {'Yes' if medicine['afternoon'] else 'No'}"
                )
                st.write(
                    f"**Night:** {'Yes' if medicine['night'] else 'No'}"
                )

        else:
            st.error("Medicine not found")


# ==========================================
# MORNING MEDICINES
# ==========================================

elif operation == "Morning Medicines":

    st.header("🌅 Morning Medicines")

    response = requests.get(
        f"{API_URL}/medicines/morning/"
    )

    if response.status_code == 200:

        medicines = response.json()

        if medicines:

            for medicine_id, medicine in medicines.items():

                st.success(
                    f"💊 {medicine['name']} - {medicine['dosage']}"
                )

        else:
            st.info("No morning medicines.")


# ==========================================
# AFTERNOON MEDICINES
# ==========================================

elif operation == "Afternoon Medicines":

    st.header("☀️ Afternoon Medicines")

    response = requests.get(
        f"{API_URL}/medicines/afternoon/"
    )

    if response.status_code == 200:

        medicines = response.json()

        if medicines:

            for medicine_id, medicine in medicines.items():

                st.info(
                    f"💊 {medicine['name']} - {medicine['dosage']}"
                )

        else:
            st.info("No afternoon medicines.")


# ==========================================
# NIGHT MEDICINES
# ==========================================

elif operation == "Night Medicines":

    st.header("🌙 Night Medicines")

    response = requests.get(
        f"{API_URL}/medicines/night/"
    )

    if response.status_code == 200:

        medicines = response.json()

        if medicines:

            for medicine_id, medicine in medicines.items():

                st.warning(
                    f"💊 {medicine['name']} - {medicine['dosage']}"
                )

        else:
            st.info("No night medicines.")


# ==========================================
# ADD MEDICINE
# ==========================================

elif operation == "Add Medicine":

    st.header("➕ Add New Medicine")

    name = st.text_input("Medicine Name")

    dosage = st.text_input("Dosage")

    morning = st.checkbox("Morning")

    afternoon = st.checkbox("Afternoon")

    night = st.checkbox("Night")

    if st.button("Add Medicine"):

        data = {
            "name": name,
            "dosage": dosage,
            "morning": morning,
            "afternoon": afternoon,
            "night": night
        }

        response = requests.post(
            f"{API_URL}/medicines/",
            json=data
        )

        if response.status_code == 200:

            result = response.json()

            st.success(result["message"])

            st.json(result)

        else:
            st.error("Failed to add medicine")


# ==========================================
# UPDATE MEDICINE
# ==========================================

elif operation == "Update Medicine":

    st.header("✏️ Update Medicine")

    medicine_id = st.number_input(
        "Medicine ID",
        min_value=1,
        step=1
    )

    name = st.text_input("Medicine Name")

    dosage = st.text_input("Dosage")

    morning = st.checkbox("Morning")

    afternoon = st.checkbox("Afternoon")

    night = st.checkbox("Night")

    if st.button("Update Medicine"):

        data = {
            "name": name,
            "dosage": dosage,
            "morning": morning,
            "afternoon": afternoon,
            "night": night
        }

        response = requests.put(
            f"{API_URL}/medicines/{medicine_id}",
            json=data
        )

        if response.status_code == 200:

            result = response.json()

            if "message" in result:

                st.success(result["message"])

                st.json(result)

        else:
            st.error("Failed to update medicine")


# ==========================================
# DELETE MEDICINE
# ==========================================

elif operation == "Delete Medicine":

    st.header("🗑️ Delete Medicine")

    medicine_id = st.number_input(
        "Enter Medicine ID",
        min_value=1,
        step=1
    )

    if st.button("Delete Medicine"):

        response = requests.delete(
            f"{API_URL}/medicines/{medicine_id}"
        )

        if response.status_code == 200:

            result = response.json()

            st.success(result["message"])

            st.json(result)

        else:
            st.error("Failed to delete medicine")
