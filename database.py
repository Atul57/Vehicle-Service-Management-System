import mysql.connector
from mysql.connector import Error
from datetime import datetime

class Database:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host='localhost',
            user='root',  # Change to your MySQL username
            password='Atul',  # Change to your MySQL password
            database='vehicle_service'
        )
        self.cursor = self.connection.cursor()

    def add_customer(self, name, phone, email=''):
        self.cursor.execute("INSERT INTO customers (name, phone, email) VALUES (%s, %s, %s)", (name, phone, email))
        self.connection.commit()
        return self.cursor.lastrowid

    def add_vehicle(self, customer_id, make, model, year, registration):
        try:
            self.cursor.execute("INSERT INTO vehicles (customer_id, make, model, year, registration) VALUES (%s, %s, %s, %s, %s)",
                                (customer_id, make, model, year, registration))
            self.connection.commit()
            return self.cursor.lastrowid
        except mysql.connector.IntegrityError:
            raise ValueError("Registration number already exists.")

    def add_service(self, vehicle_id, description, cost):
        service_date = datetime.now().strftime('%Y-%m-%d')
        self.cursor.execute("INSERT INTO services (vehicle_id, service_date, description, cost) VALUES (%s, %s, %s, %s)",
                            (vehicle_id, service_date, description, cost))
        self.connection.commit()
        return self.cursor.lastrowid

    def get_customers(self):
        self.cursor.execute("SELECT * FROM customers")
        return self.cursor.fetchall()

    def get_vehicles(self, customer_id=None):
        if customer_id:
            self.cursor.execute("SELECT * FROM vehicles WHERE customer_id=%s", (customer_id,))
        else:
            self.cursor.execute("SELECT * FROM vehicles")
        return self.cursor.fetchall()

    def get_services(self, vehicle_id=None):
        if vehicle_id:
            self.cursor.execute("SELECT * FROM services WHERE vehicle_id=%s", (vehicle_id,))
        else:
            self.cursor.execute("SELECT * FROM services ORDER BY service_date DESC")
        return self.cursor.fetchall()

    def update_service_status(self, service_id, status):
        self.cursor.execute("UPDATE services SET status=%s WHERE service_id=%s", (status, service_id))
        self.connection.commit()

    def close(self):
        if self.connection.is_connected():
            self.cursor.close()
            self.connection.close()