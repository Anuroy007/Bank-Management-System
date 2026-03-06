from database import cursor, conn


def deposit(email,amount):

    cursor.execute(
    "UPDATE users SET balance = balance + ? WHERE email=?",
    (amount,email)
    )

    cursor.execute(
    "INSERT INTO transactions(email,type,amount) VALUES(?,?,?)",
    (email,"Deposit",amount)
    )

    conn.commit()


def withdraw(email,amount):

    cursor.execute("SELECT balance FROM users WHERE email=?",(email,))
    balance = cursor.fetchone()[0]

    if amount > balance:
        return False

    cursor.execute(
    "UPDATE users SET balance = balance - ? WHERE email=?",
    (amount,email)
    )

    cursor.execute(
    "INSERT INTO transactions(email,type,amount) VALUES(?,?,?)",
    (email,"Withdraw",amount)
    )

    conn.commit()

    return True