
from config import db

patients_col = db["patients"]

patients_col.delete_many({})
patients_col.insert_one({
    "patient_id": 1,
    "name": "Patient 1",
    "diagnosis": "Healthy"
})
print("Database initialized.")
