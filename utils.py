import pandas as pd
from database import connect_db

# -------------------------
# UPLOAD CHOIR DATA
# -------------------------
def upload_choir_data(file):
    df = pd.read_excel(file)

    # Clean column names (important!)
    df.columns = df.columns.str.strip().str.lower()

    conn = connect_db()
    cursor = conn.cursor()

    for _, row in df.iterrows():
        try:
            if not identification_no or identification_no.strip() == "":
             identification_no = generate_id()
            cursor.execute("""
                INSERT OR IGNORE INTO choir_data (choir, name, identification_no, gender)
                VALUES (?, ?, ?, ?)
            """, (
                row["choir"],
                row["name"],
                row["identification_no"],
                row["gender"]
            ))
        except Exception as e:
            print("Error:", e)

    conn.commit()
    conn.close()


# -------------------------
# UPLOAD GRADUATION DATA
# -------------------------
def upload_graduation_data(file):
    df = pd.read_excel(file)

    df.columns = df.columns.str.strip().str.lower()

    conn = connect_db()
    cursor = conn.cursor()

    for _, row in df.iterrows():
        try:
            cursor.execute("""
                INSERT INTO graduation_data
                (name, institute, course_name, duration, year_of_graduation, identification_no)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                row["name"],
                row["institute"],
                row["course_name"],
                row["duration"],
                row["year_of_graduation"],
                row["identification_no"]
            ))
        except Exception as e:
            print("Error:", e)

    conn.commit()
    conn.close()
    
#EXPORT DATA 
def convert_to_csv(df):
    return df.to_csv(index=False).encode('utf-8')
    