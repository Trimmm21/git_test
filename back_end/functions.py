import mysql.connector
from back_end import classes

def ConnectDB():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",  # Κενός κωδικός για XAMPP
            database="eCar_db"
        )
        cursor = conn.cursor(dictionary=True, buffered=True)
        return conn, cursor
    except mysql.connector.Error as err:
        print(f"Σφάλμα σύνδεσης με τη βάση: {err}")
        return None

def CheckCarExists(car: classes.Car):
    db_conn = ConnectDB()
    if not db_conn: return False
    conn, db = db_conn
    try:
        query = "select * from cars where license_plate=%s"
        db.execute(query, (car.plate,))
        res = db.fetchone()
        return res is not None
    except mysql.connector.Error as err:
        print(f"Σφάλμα CheckCarExists: {err}")
        return False
    finally:
        if db: db.close()
        if conn: conn.close()

def GetCars():
    db_conn = ConnectDB()
    if not db_conn: return [] # Αν δεν μπει στη βάση, γυρνάει κενή λίστα (δεν κρασάρει)
    conn, db = db_conn
    try:
        query = "select * from cars;"
        db.execute(query)
        cars = db.fetchall()
        return cars
    except mysql.connector.Error as err:
        print(f"Σφάλμα GetCars: {err}")
        return []
    finally:
        if db: db.close()
        if conn: conn.close()

def CreateCar(car: classes.Car):
    db_conn = ConnectDB()
    if not db_conn: return False
    conn, db = db_conn
    try:
        if CheckCarExists(car):
            print("Car already exists")
            return False
        query = """INSERT INTO cars (brand, model, production_year, license_plate, seats, cc, state, car_description, fuel_type, transmission_type, horsepower, image_path, price, availability) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
        db.execute(query, (car.brand, car.model, car.prod_year, car.plate, car.seats, car.cc, car.state, car.desc, car.fuel, car.trans, car.horsepower, car.imgPath, car.price, car.availability))
        conn.commit()
        return True
    except mysql.connector.Error as err:
        print(f"Σφάλμα CreateCar: {err}")
        return False
    finally:
        if db: db.close()
        if conn: conn.close()

def FilterCars(price: float, year: int, cc: int , horses: int):
    db_conn = ConnectDB()
    if not db_conn: return []
    conn, db = db_conn
    try:
        query = "select * from cars where 1=1"
        if price is not None: query += f" and price='{price}'"
        if year is not None: query += f" and production_year='{year}'"
        if cc is not None: query += f" and cc='{cc}'"
        if horses is not None: query += f" and horsepower='{horses}'"
        query += ";"
        db.execute(query)
        return db.fetchall()
    except mysql.connector.Error as err:
        print(f"Σφάλμα FilterCars: {err}")
        return []
    finally:
        if db: db.close()
        if conn: conn.close()

def CheckUserExists(user: classes.User):
    db_conn = ConnectDB()
    if not db_conn: return False
    conn, db = db_conn
    try:
        query = "select * from users where email=%s"
        db.execute(query, (user.email,))
        res = db.fetchone()
        return res is not None
    except mysql.connector.Error as err:
        print(f"Σφάλμα CheckUserExists: {err}")
        return False
    finally:
        if db: db.close()
        if conn: conn.close()

def CreateUser(user: classes.User):
    db_conn = ConnectDB()
    if not db_conn: return False
    conn, db = db_conn
    try:
        if CheckUserExists(user):
            return False
        query = """INSERT INTO users (user_password, user_role, first_name, surname, email, phone_number, license_number, license_type) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
        db.execute(query, (user.password, user.role, user.firstname, user.surname, user.email, user.phone, user.license_no, user.license_type))
        conn.commit()
        return True
    except mysql.connector.Error as err:
        print(f"Σφάλμα CreateUser: {err}")
        return False
    finally:
        if db: db.close()
        if conn: conn.close()

def DeleteCar(car: classes.Car):
    db_conn = ConnectDB()
    if not db_conn: return False
    conn, db = db_conn
    try:
        if not CheckCarExists(car):
            return False
        query = "delete from cars where car_id=%s"
        db.execute(query, (car.car_id,))
        conn.commit()
        return True
    except Exception as err:
        print(f"Σφάλμα DeleteCar: {err}")
        return False
    finally:
        if db: db.close()
        if conn: conn.close()