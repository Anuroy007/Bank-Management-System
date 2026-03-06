import bcrypt
from database import cursor, conn


def hash_pin(pin):
    return bcrypt.hashpw(pin.encode(), bcrypt.gensalt())


def verify_pin(pin, hashed):
    return bcrypt.checkpw(pin.encode(), hashed)


def register(name,email,pin):

    hashed = hash_pin(pin)

    cursor.execute(
        "INSERT INTO users(name,email,pin,balance) VALUES(?,?,?,?)",
        (name,email,hashed,0)
    )

    conn.commit()


def login(email,pin):

    cursor.execute("SELECT * FROM users WHERE email=?", (email,))
    user = cursor.fetchone()

    if user and verify_pin(pin,user[3]):
        return user

    return None