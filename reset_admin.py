import hashlib
from database import connect_db

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

conn = connect_db()
c = conn.cursor()

# delete old admin
c.execute("DELETE FROM users WHERE username='admin'")

# insert correct hashed admin
hashed = hash_password("1234")

c.execute("""
INSERT INTO users (username, password, role)
VALUES (?, ?, ?)
""", ("admin", hashed, "admin"))

conn.commit()
conn.close()

print("Admin reset successfully")