import time
from config import client, db

patients_col = db["patients"]

# Chờ 5s cho Transaction A cập nhật nhưng chưa commit
time.sleep(5)

with client.start_session() as session:
    with session.start_transaction():
        doc = patients_col.find_one({"patient_id": 1}, session=session)
        print(f"Transaction B đọc dữ liệu: diagnosis = {doc['diagnosis']}")
        print("Nếu là 'Healthy' => Isolation OK (không thấy thay đổi chưa commit).")
