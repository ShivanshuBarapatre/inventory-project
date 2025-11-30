# 🚀 DevOps & Backend Challenge: Legacy Migration

**Student:** Shivanshu  
**Roll Number:** 54  

This project is my submission for the **DevOps & Backend Legacy Migration Challenge**.  
The project modernizes a legacy JSON-based inventory system by migrating it into a real database, building a REST API, configuring Nginx reverse proxy, setting up a systemd background service, and exposing the API publicly via ngrok.

---

# 📦 Project Features

## ✅ 1. Database Migration (SQLite)
- Reads data from `inventory.json` and `categories.json`
- Migrates all records into a proper SQL database (`database.db`)
- Script used: `migration.py`

## ✅ 2. REST API (FastAPI)
Runs on: **http://localhost:8000**

### Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/products` | GET | Returns all products from the SQL database |
| `/api/order` | POST | Accepts `{ "product_id": X, "quantity": Y }`, calculates price using `lib.py`, updates stock |

### Requirements Met
✔ Uses legacy price calculation logic from `lib.py`  
✔ Updates product stock in the database automatically

---

# 🔐 3. Nginx Reverse Proxy (Port 80 → 8000)
Nginx forwards all API traffic:
http://localhost/api/
... → http://127.0.0.1:8000/api/
...


Nginx configuration file included:  
`nginx_inventory.conf`

---

# ⚙️ 4. Systemd Background Service
A systemd unit file (`inventory.service`) ensures:

- App runs in background  
- App restarts automatically  
- App starts on system boot  

Command used for status (shown in screenshot):

systemctl status inventory.service

---

# 🌍 5. Public Access (ngrok)

The API is accessible publicly at:
https://screwy-timothy-tipsily.ngrok-free.dev/api/products


Screenshot included in `browser_proof.png`.

---

# 📁 Project Structure

inventory-project/
│ main.py
│ migration.py
│ lib.py
│ inventory.json
│ categories.json
│ requirements.txt
│ database.db
│ nginx_inventory.conf
│ inventory.service
│ README.md
│
└── screenshots/
├── db_proof.png
├── logic_proof.png
├── service_status.png
└── browser_proof.png


---

# 📸 Required Screenshots (Included in /screenshots)

### 1️⃣ db_proof.png  
SQL JOIN query showing migrated data.

### 2️⃣ logic_proof.png  
`POST /api/order` output showing total price & stock deduction.

### 3️⃣ service_status.png  
Status of systemd service.

### 4️⃣ browser_proof.png  
Working public ngrok URL for `/api/products`.

---

# ▶️ How to Run This Project

### 1. Activate Virtual Environment
```bash
source venv/bin/activate
2. Install Requirements
pip install -r requirements.txt

3. Run the Migration Script
python migration.py

4. Start the API Server
uvicorn main:app --host 127.0.0.1 --port 8000

5. Test the Endpoints
curl http://localhost:8000/api/products

curl -X POST http://localhost/api/order \
     -H "Content-Type: application/json" \
     -d '{"product_id":101,"quantity":2}'

🧩 Useful Commands
Nginx
sudo systemctl restart nginx
sudo systemctl status nginx

Systemd Service
sudo systemctl start inventory.service
sudo systemctl enable inventory.service
sudo systemctl status inventory.service

ngrok
ngrok http 80

📮 Submission Details

GitHub Repository:
https://github.com/ShivanshuBarapatre/inventory-project

Public URL (ngrok):
https://screwy-timothy-tipsily.ngrok-free.dev/api/products
