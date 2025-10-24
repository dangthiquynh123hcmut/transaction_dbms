from datetime import datetime
import pandas as pd
from config import client, db, EXCEL_ABS_PATH

patients_col = db["patients"]
records_col = db["records"]

df = pd.read_excel(EXCEL_ABS_PATH)

# Xóa dữ liệu cũ
patients_col.delete_many({})
records_col.delete_many({})

# Transaction
with client.start_session() as session:
    try:
        with session.start_transaction():
            for _, row in df.iterrows():
                patient_id = int(row["Patient ID"])
                notes = str(row["Clinician's Notes"]).strip()

                existing = patients_col.find_one({"patient_id": patient_id}, session=session)
                if not existing:
                    patients_col.insert_one({
                        "patient_id": patient_id,
                        "name": f"Patient {patient_id}",
                        "created_at": datetime.now()
                    }, session=session)

                # test rollback
                if patient_id ==7:
                    raise Exception(f"Fake error when inserting patient {patient_id}")

                records_col.insert_one({
                    "patient_id": patient_id,
                    "clinician_notes": notes,
                    "created_at": datetime.now()
                }, session=session)

    except Exception as e:
        print(f"Transaction aborted: {e}")

patients_count = patients_col.count_documents({})
records_count = records_col.count_documents({})

print(f"- Patients count: {patients_count}")
print(f"- Records count: {records_count}")

if patients_count == 0 and records_count == 0:
    print("Atomicity: Rollback thành công")
elif patients_count == len(df) and records_count == len(df):
    print("Atomicity: Commit thành công")
else:
    print("Atomicity FAIL.")

#Consistency
for rec in records_col.find({}):
    if not patients_col.find_one({"patient_id": rec["patient_id"]}):
        print("Consistency FAIL")
        break
else:
    print("Consistency")
