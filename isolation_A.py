import time
from config import client, db

patients_col = db["patients"]


with client.start_session() as session:
    with session.start_transaction():
        print("In transaction?", session.in_transaction)
        patients_col.update_one(
            {"patient_id": 1},
            {"$set": {"diagnosis": "In Progress"}},
            session=session
        )

        print("Transaction A: Đã cập nhật nhưng CHƯA COMMIT.")
        time.sleep(20)

        print("Transaction A COMMIT.")
