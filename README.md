# 🧠 MongoDB Multi-Document Transaction Demo (Python)

Dự án này minh họa cách **sử dụng MongoDB Transaction** để đảm bảo **tính ACID (Atomicity, Consistency, Isolation, Durability)** khi thao tác trên **nhiều collection cùng lúc**.  
Dữ liệu ví dụ được lấy từ file Excel mô tả thông tin bệnh nhân và ghi chú lâm sàng của bác sĩ.

---

## Setup Instructions

### Setup Mongodb Database

1. **Create a Mongodb database**:


2. **Configure the environment settings**:

### Setup Django Application

1. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```
2. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
