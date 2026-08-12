from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Medicine Schedule Management API ")


# ==========================================
# IN-MEMORY DATABASE
# ==========================================

medicines_db = {
    1: {
        "name": "Paracetamol",
        "dosage": "500mg",
        "morning": True,
        "afternoon": False,
        "night": True
    },
    2: {
        "name": "Vitamin Tablet",
        "dosage": "1 tablet",
        "morning": True,
        "afternoon": False,
        "night": False
    },
    3: {
        "name": "Medicine C",
        "dosage": "1 tablet",
        "morning": False,
        "afternoon": True,
        "night": False
    }
}


# ==========================================
# DATA VALIDATION MODEL
# ==========================================

class Medicine(BaseModel):
    name: str
    dosage: str
    morning: bool
    afternoon: bool
    night: bool


# ==========================================
# CREATE (POST) - Add Medicine
# ==========================================

@app.post("/medicines/")
def create_medicine(medicine: Medicine):

    new_id = max(medicines_db.keys()) + 1

    medicines_db[new_id] = medicine.model_dump()

    return {
        "message": "Medicine added successfully",
        "id": new_id,
        "medicine": medicines_db[new_id]
    }


# ==========================================
# READ (GET) - View All Medicines
# ==========================================

@app.get("/medicines/")
def get_medicines():

    return medicines_db


# ==========================================
# READ (GET) - View Medicine by ID
# ==========================================

@app.get("/medicines/{medicine_id}")
def get_medicine(medicine_id: int):

    if medicine_id in medicines_db:
        return medicines_db[medicine_id]

    return {"message": "Medicine not found"}


# ==========================================
# READ (GET) - Morning Medicines
# ==========================================

@app.get("/medicines/morning/")
def get_morning_medicines():

    filtered = {
        medicine_id: medicine
        for medicine_id, medicine in medicines_db.items()
        if medicine["morning"] == True
    }

    return filtered


# ==========================================
# READ (GET) - Afternoon Medicines
# ==========================================

@app.get("/medicines/afternoon/")
def get_afternoon_medicines():

    filtered = {
        medicine_id: medicine
        for medicine_id, medicine in medicines_db.items()
        if medicine["afternoon"] == True
    }

    return filtered


# ==========================================
# READ (GET) - Night Medicines
# ==========================================

@app.get("/medicines/night/")
def get_night_medicines():

    filtered = {
        medicine_id: medicine
        for medicine_id, medicine in medicines_db.items()
        if medicine["night"] == True
    }

    return filtered


# ==========================================
# UPDATE (PUT) - Update Medicine
# ==========================================

@app.put("/medicines/{medicine_id}")
def update_medicine(
    medicine_id: int,
    medicine: Medicine
):

    if medicine_id in medicines_db:

        medicines_db[medicine_id] = medicine.model_dump()

        return {
            "message": "Medicine updated successfully",
            "medicine": medicines_db[medicine_id]
        }

    return {"message": "Medicine not found"}


# ==========================================
# DELETE (DELETE) - Delete Medicine
# ==========================================

@app.delete("/medicines/{medicine_id}")
def delete_medicine(medicine_id: int):

    if medicine_id in medicines_db:

        deleted_medicine = medicines_db.pop(medicine_id)

        return {
            "message": "Medicine deleted successfully",
            "medicine": deleted_medicine
        }

    return {"message": "Medicine not found"}
