# 🚗 VSMS — Vehicle Service Management System

A web-based application built with **Streamlit** and **MySQL** to manage vehicle servicing, customer records, billing, and service status tracking.

---

## 📋 Features

### 👤 User Panel
- Enter customer and vehicle details
- Select from a predefined list of services with fixed pricing
- Auto-calculate total cost
- Generate and download a text invoice

### 🔐 Admin Panel (Protected Login)
- **Dashboard** — view total customers, vehicles, services, revenue metrics, and a daily revenue trend chart
- **Customers** — browse all registered customers
- **Vehicles** — browse all registered vehicles
- **Services** — view all service records with color-coded status (Pending / In Progress / Completed)
- **Update Status** — change the status of any service record
- **Logout**

---

## 🛠 Services & Pricing

| Service          | Price (₹) |
|------------------|-----------|
| Car Wash         | 200       |
| Engine Tune-Up   | 1,500     |
| Oil Change       | 800       |
| Brake Check      | 500       |
| Wheel Alignment  | 700       |
| Full Service     | 3,000     |

---

## 🗄️ Database Schema

The application uses a MySQL database named `vehicle_service` with three tables:

### `customers`
| Column | Type    |
|--------|---------|
| id     | INT PK  |
| name   | VARCHAR |
| phone  | VARCHAR |
| email  | VARCHAR |

### `vehicles`
| Column          | Type         |
|-----------------|--------------|
| id              | INT PK       |
| customer_id     | INT FK       |
| make            | VARCHAR      |
| model           | VARCHAR      |
| year            | INT          |
| registration    | VARCHAR UNIQUE |

### `services`
| Column       | Type    |
|--------------|---------|
| service_id   | INT PK  |
| vehicle_id   | INT FK  |
| service_date | DATE    |
| description  | TEXT    |
| cost         | DECIMAL |
| status       | VARCHAR (default: 'Pending') |

---

## ⚙️ Setup & Installation

### 1. Prerequisites
- Python 3.8+
- MySQL Server
- pip

### 2. Install Dependencies

```bash
pip install streamlit pandas mysql-connector-python
```

### 3. Configure MySQL

Create the database and tables:

```sql
CREATE DATABASE vehicle_service;

USE vehicle_service;

CREATE TABLE customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    phone VARCHAR(20),
    email VARCHAR(100)
);

CREATE TABLE vehicles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    make VARCHAR(50),
    model VARCHAR(50),
    year INT,
    registration VARCHAR(20) UNIQUE,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

CREATE TABLE services (
    service_id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_id INT,
    service_date DATE,
    description TEXT,
    cost DECIMAL(10, 2),
    status VARCHAR(20) DEFAULT 'Pending',
    FOREIGN KEY (vehicle_id) REFERENCES vehicles(id)
);
```

### 4. Update Database Credentials

Edit `database.py` and update your MySQL credentials:

```python
self.connection = mysql.connector.connect(
    host='localhost',
    user='your_username',      # ← Change this
    password='your_password',  # ← Change this
    database='vehicle_service'
)
```

### 5. Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## 🔐 Admin Credentials

| Username | Password |
|----------|----------|
| admin    | 1234     |

> ⚠️ **Security Note:** Change the default admin credentials before deploying to production. Consider storing credentials in environment variables or a hashed format rather than hardcoding them in `app.py`.

---

## 📁 Project Structure

```
vsms/
├── app.py          # Main Streamlit UI (User & Admin panels)
├── database.py     # MySQL database connection and queries
└── README.md       # Project documentation
```

---

## 🚀 Future Improvements

- Hashed password authentication for admin
- Multi-admin support with role-based access
- SMS/email notifications for service status updates
- PDF invoice generation
- Search and filter on customer/vehicle/service tables
- Appointment scheduling module

---

## 📄 License

This project is for educational/internal use. Modify freely for your requirements.
