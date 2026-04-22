
import streamlit as st
from database import create_tables, connect_db
from auth import login
from utils import upload_choir_data, upload_graduation_data, convert_to_csv
import pandas as pd
import streamlit as st
import io
import plotly.express as px
from database import connect_db
import hashlib
from streamlit_option_menu import option_menu
import base64

st.markdown("""
<style>

/* Remove top padding from main app */
.block-container {
    padding-top: 1rem !important;
}

/* Remove space at top of sidebar */
[data-testid="stSidebar"] > div:first-child {
    padding-top: 0rem !important;
}

/* Optional: remove extra margin inside sidebar */
[data-testid="stSidebar"] {
    padding-top: 0rem !important;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>

/* Import clean modern font */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&display=swap');

html, body, [class*="css"]  {
    font-family: 'Inter', sans-serif;
}

/* App background */


/* Headings */
h1, h2, h3 {
    color: #0f172a;
}

/* Buttons */
.stButton>button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    height: 45px;
    font-weight: 600;
    transition: 0.3s;
}

.stButton>button:hover {
    background-color: #1d4ed8;
}

/* Cards */


.card:hover {
    transform: translateY(-5px);
}




</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>

/* SIDEBAR SELECTED ITEM */
[data-testid="stSidebar"] .css-1d391kg,
[data-testid="stSidebar"] .css-1v3fvcr,
[data-testid="stSidebar"] .css-1cpxqw2 {
    background-color: #22c55e !important;
    color: white !important;
}

/* RADIO BUTTON SELECTED */
.stRadio [aria-checked="true"] {
    background-color: #22c55e !important;
}

/* CHECKBOX / TOGGLE */
.stCheckbox input:checked + div {
    background-color: #22c55e !important;
}

/* BUTTONS */
.stButton>button {
    background-color: #22c55e !important;
}

.stButton>button:hover {
    background-color: #16a34a !important;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>

.stButton>button {
    border-radius: 10px;
    height: 45px;
}
.stDownloadButton>button {
    border-radius: 10px;
    background-color: #1d4ed8;
    color: white;
}
</style>
""", unsafe_allow_html=True)


create_tables()

st.set_page_config(page_title="Choir Tracker", layout="wide")

icons = {}

icons["students"] = """
<svg width="32" height="32" fill="#2563eb" viewBox="0 0 24 24">
<path d="M16 11c1.66 0 3-1.34 3-3S17.66 5 16 5s-3 
1.34-3 3 1.34 3 3 3zm-8 0c1.66 0 3-1.34 
3-3S9.66 5 8 5 5 6.34 5 8s1.34 3 3 3zm0 
2c-2.67 0-8 1.34-8 4v3h16v-3c0-2.66-5.33-4-8-4zm8 
0c-.29 0-.62.02-.97.05 1.16.84 1.97 
2.01 1.97 3.45V20h6v-3c0-2.66-5.33-4-8-4z"/>
</svg>
"""
icons["graduates"] = """
<svg width="32" height="32" fill="#16a34a" viewBox="0 0 24 24">
<path d="M12 3L1 9l11 6 9-4.91V17h2V9L12 3zm0 13L3.74 
9 12 4.26 20.26 9 12 16zm-6 2v2h12v-2H6z"/>
</svg>
"""
icons["status"] = """
<svg width="32" height="32" fill="#ef4444" viewBox="0 0 24 24">
<path d="M12 2a10 10 0 1 0 10 10A10.01 
10.01 0 0 0 12 2zm1 14h-2v-2h2zm0-4h-2V6h2z"/>
</svg>
"""
icons["performance"] = """
<svg width="32" height="32" fill="#f59e0b" viewBox="0 0 24 24">
<path d="M3 17h2v-7H3v7zm4 0h2V7H7v10zm4 
0h2v-4h-2v4zm4 0h2v-9h-2v9zm4 
0h2V5h-2v12z"/>
</svg>
"""
icons["choir"] = """
<svg width="32" height="32" fill="#8b5cf6" viewBox="0 0 24 24">
<path d="M12 3v10.55A4 4 0 1 0 14 17V7h4V3h-6z"/>
</svg>
"""
icons["search"] = """
<svg width="32" height="32" fill="#0ea5e9" viewBox="0 0 24 24">
<path d="M10 2a8 8 0 1 1-5.293 
14.293l-3.707 3.707 1.414 1.414 
3.707-3.707A8 8 0 0 1 10 2z"/>
</svg>
"""
icons["download"] = """
<svg width="32" height="32" fill="#22c55e" viewBox="0 0 24 24">
<path d="M5 20h14v-2H5v2zM12 
2v12l4-4h-3V2h-2v8H8l4 4z"/>
</svg>
"""
icons["settings"] = """
<svg width="32" height="32" fill="#64748b" viewBox="0 0 24 24">
<path d="M19.14 12.94a7.49 7.49 0 0 
0 .05-.94 7.49 7.49 0 0 
0-.05-.94l2.03-1.58a.5.5 0 0 
0 .12-.64l-1.92-3.32a.5.5 0 0 
0-.6-.22l-2.39.96a7.28 7.28 0 0 
0-1.63-.94l-.36-2.54A.5.5 0 0 
0 13.9 2h-3.8a.5.5 0 0 
0-.49.42l-.36 2.54a7.28 7.28 0 0 
0-1.63.94l-2.39-.96a.5.5 0 0 
0-.6.22L2.71 8.48a.5.5 0 0 
0 .12.64l2.03 1.58a7.49 7.49 0 0 
0 0 1.88l-2.03 1.58a.5.5 0 0 
0-.12.64l1.92 3.32a.5.5 0 0 
0 .6.22l2.39-.96c.5.38 1.04.7 
1.63.94l.36 2.54a.5.5 0 0 
0 .49.42h3.8a.5.5 0 0 
0 .49-.42l.36-2.54c.59-.24 
1.13-.56 1.63-.94l2.39.96a.5.5 0 0 
0 .6-.22l1.92-3.32a.5.5 0 0 
0-.12-.64l-2.03-1.58zM12 
15.5A3.5 3.5 0 1 1 15.5 
12 3.5 3.5 0 0 1 12 15.5z"/>
</svg>
"""
icons["upload"] = """
<svg width="32" height="32" viewBox="0 0 24 24" fill="#0ea5e9" xmlns="http://www.w3.org/2000/svg">
<path d="M12 2L8 6h3v6h2V6h3l-4-4z"/>
<path d="M4 14v6h16v-6h-2v4H6v-4H4z"/>
</svg>
"""
icons["upload_cloud"] = """
<svg width="32" height="32" viewBox="0 0 24 24" fill="#0ea5e9" xmlns="http://www.w3.org/2000/svg">
<path d="M19 18H6a4 4 0 0 1 0-8 5 5 0 0 1 9.9-1A4 4 0 0 1 19 18z"/>
<path d="M12 12v6"/>
<path d="M9 15l3-3 3 3"/>
</svg>
"""
icons["ranking"] = """
<svg width="32" height="32" viewBox="0 0 24 24" fill="#f59e0b" xmlns="http://www.w3.org/2000/svg">
<path d="M7 21h10v-2H7v2z"/>
<path d="M12 17c3.31 0 6-2.69 6-6V3h-3V1H9v2H6v8c0 3.31 2.69 6 6 6z"/>
<path d="M8 11V5h2v6H8zm6 0V5h2v6h-2z"/>
</svg>
"""
icons["analysis"] = """
<svg width="32" height="32" viewBox="0 0 24 24" fill="#2563eb" xmlns="http://www.w3.org/2000/svg">
<path d="M3 3h2v18H3V3zm4 10h2v8H7v-8zm4-6h2v14h-2V7zm4 4h2v10h-2V11zm4-8h2v18h-2V3z"/>
</svg>
"""
icons["dashboard"] = """
<svg width="32" height="32" viewBox="0 0 24 24" fill="#2563eb" xmlns="http://www.w3.org/2000/svg">
<path d="M3 13h8V3H3v10zm0 8h8v-6H3v6zm10 0h8V11h-8v10zm0-18v6h8V3h-8z"/>
</svg>
"""
icons["tracking"] = """
<svg width="32" height="32" viewBox="0 0 24 24" fill="#10b981" xmlns="http://www.w3.org/2000/svg">
    <path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7z"/>
    <circle cx="12" cy="9" r="2.5" fill="white"/>
</svg>
"""
icons["tracking_alt"] = """
<svg width="32" height="32" viewBox="0 0 24 24" fill="#10b981" xmlns="http://www.w3.org/2000/svg">
    <path d="M3 17h3l2-5 4 8 3-6 2 3h4" stroke="#10b981" stroke-width="2" fill="none"/>
</svg>
"""
st.markdown("""
<style>

/* REMOVE TOP PADDING IN SIDEBAR */
[data-testid="stSidebar"] > div:first-child {
    padding-top: 0rem !important;
}

/* REMOVE EXTRA TOP SPACING CONTAINER */
[data-testid="stSidebar"] .block-container {
    padding-top: 0rem !important;
}

/* REMOVE HEADER GAP (Streamlit reserves this space) */
[data-testid="stSidebarNav"] {
    margin-top: 0rem !important;
    padding-top: 0rem !important;
}

/* OPTIONAL: tighten overall sidebar spacing */
[data-testid="stSidebar"] {
    margin-top: -20px !important;
}
</style>
""", unsafe_allow_html=True)
# ---------------- LOGIN ----------------
if not login():
    st.stop()
#if st.session_state["logged_in"]:   
# AFTER LOGIN SCREEN
    #st.sidebar.success("🟢 Admin Logged In")

    #if st.sidebar.button("Logout"):
        #st.session_state["logged_in"] = False

 # ---------------- GLOBAL SEARCH ----------------

#col1, col2 = st.columns([3, 1])
#with col2:
  # ---------------- GLOBAL SEARCH ----------------
  #search_query = st.text_input("🔍 Search by Name or ID", placeholder="Type here and press Enter...")

#if search_query:
    #import pandas as pd

    #conn = connect_db()

    #choir_df = pd.read_sql("SELECT * FROM choir_data", conn)
    #grad_df = pd.read_sql("SELECT * FROM graduation_data", conn)

    #merged = pd.merge(
        #choir_df,
        #grad_df,
        #on="identification_no",
        #how="left"
    #)

   # result = merged[
        #(merged["name_x"].str.contains(search_query, case=False, na=False)) |
        #(merged["identification_no"].astype(str).str.contains(search_query, na=False))
   # ]

    #st.subheader("🔎 Search Results")

    #if result.empty:
       # st.warning("No results found")
   # else:
       # st.dataframe(result)'''
# ---------------- SIDEBAR ----------------
st.markdown("""
<style>

/* ================= SIDEBAR BACKGROUND ================= */
[data-testid="stSidebar"] {
    background-color: #0f172a !important;
}

/* ================= SIDEBAR TEXT ================= */
[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

/* ================= RADIO MENU ITEMS ================= */
[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding: 10px 12px;
    border-radius: 8px;
    margin-bottom: 5px;
    transition: 0.2s;
}

/* HOVER EFFECT */
[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background-color: rgba(34, 197, 94, 0.15) !important;
    cursor: pointer;
}

/* SELECTED ITEM (MAIN FIX) */
[data-testid="stSidebar"] div[role="radiogroup"] label[aria-checked="true"] {
    background-color: #22c55e !important;
    color: white !important;
}

/* ================= SELECTBOX (if used in sidebar) ================= */
[data-testid="stSidebar"] .stSelectbox {
    border-radius: 8px;
}

/* ================= BUTTONS ================= */
[data-testid="stSidebar"] .stButton>button {
    background-color: #22c55e !important;
    color: white !important;
    border-radius: 8px;
}

[data-testid="stSidebar"] .stButton>button:hover {
    background-color: #16a34a !important;
}
[data-testid="stSidebarNav"] li a[aria-current="page"] {
    background-color: #22c55e !important;
    color: white !important;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    def get_base64(image_path):
        with open(image_path, "rb") as img:
            data = base64.b64encode(img.read()).decode()
        ext = image_path.split(".")[-1]
        return data, ext
    st.markdown("""
            <div style="text-align:center; margin-bottom:10px;">
                <img src="data:image/png;base64,{logo}" style="
                    width:150px;
                    height:60px;
                    border-radius:12px;
                    border-radius: 30%;
                    transform: translateY(-5px);
                ">
            </div>
            """.format(logo=get_base64("assets/logo.png")[0]), unsafe_allow_html=True)

   

    menu = option_menu(
        menu_title="Navigation",
        options=[
            "Dashboard",
            "Upload Data",
            "Search Student",
            "Choir Analytics",
            "Export Reports",
            "User Management"
        ],
        icons=[
            "speedometer2",
            "cloud-upload",
            "search",
            "bar-chart",
            "download",
            "people"
        ],
        default_index=0
    )
st.sidebar.markdown("---")

st.sidebar.write(" Admin Panel")
st.sidebar.markdown("###  Profile")
st.sidebar.write(f"**Role:** {st.session_state.get('role', 'admin')}")
st.sidebar.write("**System:** Choir Tracker v1.0")
# 🔐 LOGIN STATUS (NOW AT BOTTOM)
st.sidebar.markdown("---")
if st.session_state.get("logged_in"):
    st.sidebar.success(" Admin Logged In")

    if st.sidebar.button("Logout"):
        st.session_state["logged_in"] = False
        st.rerun()

conn = connect_db()

# ---------------- UPLOAD DATA ----------------
def get_choir_template():
    df = pd.DataFrame(columns=[
        "identification_no",
        "name",
        "gender",
        "choir"
    ])

    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="choir_data")

    return buffer.getvalue()


def get_graduation_template():
    df = pd.DataFrame(columns=[
        "identification_no",
        "institute",
        "course_name",
        "duration",
        "year_of_graduation"
    ])

    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="graduation_data")

    return buffer.getvalue()
if menu == "Upload Data":
    st.markdown(f"""
<div style="
    display: flex; 
    justify-content: center; 
    align-items: center; 
    padding: 20px; 
    width: 100%;
    border-radius:12px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.05);
">
    <div style="display: flex; align-items: center; gap: 12px;">
        <div>{icons["upload_cloud"]}</div>
        <div style="font-size: 32px; font-weight: 600;">Upload Data</div>
    </div>
</div>
""", unsafe_allow_html=True)

    

    

    col1, col2 = st.columns(2)

    # ================= EXPORT =================
    with col1:
        st.markdown("#### Choose Excel File")
        st.info("Supported format: .xlsx (Max: 200MB)")
        st.download_button(
            "Choir xlsx",
            get_choir_template(),
            file_name="choir_template.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        st.download_button(
            "Graduation xlsx",
            get_graduation_template(),
            file_name="graduation_template.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    # ================= IMPORT =================
    
    with col2:
        st.markdown("#### Import")

        choir_file = st.file_uploader("Upload Choir Data", type=["xlsx"])
        grad_file = st.file_uploader("Upload Graduation Data", type=["xlsx"])

        conn = connect_db()
        cursor = conn.cursor()

        # ---------------- CHOIR UPLOAD ----------------
        if choir_file:
            df = pd.read_excel(choir_file)

            for _, row in df.iterrows():

                identification_no = row.get("identification_no")

                if not identification_no or str(identification_no).strip() == "":
                    identification_no = generate_id()

                cursor.execute("""
                    INSERT OR IGNORE INTO choir_data
                    (choir, name, identification_no, gender)
                    VALUES (?, ?, ?, ?)
                """, (
                    row.get("choir"),
                    row.get("name"),
                    identification_no,
                    row.get("gender")
                ))

            conn.commit()
            st.success(" Choir uploaded successfully")

        # ---------------- GRADUATION UPLOAD ----------------
        if grad_file:
            df2 = pd.read_excel(grad_file)

            for _, row in df2.iterrows():
                cursor.execute("""
                    INSERT OR IGNORE INTO graduation_data
                    (identification_no, year_of_graduation)
                    VALUES (?, ?)
                """, (
                    row.get("identification_no"),
                    row.get("year_of_graduation")
                ))

            conn.commit()
            st.success(" Graduation uploaded successfully")

    # ---------------- REFRESH DATA ----------------
    df = pd.read_sql("SELECT * FROM choir_data", conn)
# ---------------- DASHBOARD ----------------



if menu == "Dashboard":
   
    
    st.markdown(f"""
<div style="
    display: flex; 
    justify-content: center; 
    align-items: center; 
    padding: 20px; 
    width: 100%;
    border-radius:12px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.05);
">
    <div style="display: flex; align-items: center; gap: 12px;">
        <div>{icons["dashboard"]}</div>
        <div style="font-size: 32px; font-weight: 600;">Dashboard</div>
    </div>
</div>
""", unsafe_allow_html=True)
    st.caption("Track student performance and graduation insights")
    st.divider()
    # LOAD DATA
    conn = connect_db()
    choir_df = pd.read_sql("SELECT * FROM choir_data", conn)
    grad_df = pd.read_sql("SELECT * FROM graduation_data", conn)

    # MERGE DATA
    merged = pd.merge(
        choir_df,
        grad_df,
        on="identification_no",
        how="left"
    )
    # REMOVE DUPLICATES
    merged = merged.sort_values(by="year_of_graduation", ascending=False)
    merged = merged.drop_duplicates(subset="identification_no", keep="first")
    # ---------------- FILTER PANEL ----------------
    
    st.markdown("### Sort By")

    col1, col2, col3 = st.columns(3)

    with col1:
        choir_filter = st.multiselect(
            " Choir",
            options=sorted(merged["choir"].dropna().unique())
        )

    with col2:
        year_filter = st.multiselect(
            " Graduation Year",
            options=sorted(merged["year_of_graduation"].dropna().unique())
        )

    with col3:
        gender_filter = st.multiselect(
            " Gender",
            options=sorted(merged["gender"].dropna().unique())
        )
    filtered_df = merged.copy()

    if choir_filter:
        filtered_df = filtered_df[filtered_df["choir"].isin(choir_filter)]

    if year_filter:
        filtered_df = filtered_df[filtered_df["year_of_graduation"].isin(year_filter)]

    if gender_filter:
        filtered_df = filtered_df[filtered_df["gender"].isin(gender_filter)]
    if st.button(" Reset "):
     st.rerun()
    # ---------------- KPI METRICS ----------------
    total_students = len(filtered_df)
    total_graduates = filtered_df["year_of_graduation"].notna().sum()
    not_graduated = total_students - total_graduates

    def card(title, value, icon, color):
        st.markdown(f"""
        <div style="
            background: var(--card-color);
            padding:20px;
            border-radius:14px;
            box-shadow:0px 4px 15px rgba(0,0,0,0.08);
            text-align:center;
            border-left:6px solid {color};
            transition:0.3s;
        ">
            <div style="font-size:28px;">{icon}</div>
            <h4 style="margin:10px 0;color:#64748b;">{title}</h4>
            <h2 style="margin:0;color:{color};">{value}</h2>
        </div>
        """, unsafe_allow_html=True)
     
    col1, col2, col3 = st.columns(3)

    with col1:
        card("Total Students", total_students, icons["students"], "#2563eb")

    with col2:
        card("Graduates", total_graduates,icons["graduates"], "#16a34a")

    with col3:
        card("Not Graduated", not_graduated, icons["status"], "#ef4444")

    st.divider()

    # ---------------- GRADUATION BY CHOIR ----------------
    st.markdown(f"""
<div style="display:flex; align-items:center; gap:8px;">
    <div>{icons["performance"]}</div>
    <div style="font-size:32px; font-weight:600;">Graduation by Choir
</div>
</div>
""", unsafe_allow_html=True)

    choir_stats = filtered_df.groupby("choir")["year_of_graduation"].count().reset_index()
    choir_stats.columns = ["Choir", "Graduates"]

    fig1 = px.bar(
        choir_stats,
        x="Choir",
        y="Graduates",
        text="Graduates",
        title="Graduates per Choir"
    )
    fig1.update_layout(
    plot_bgcolor="var(--card-color)",
    paper_bgcolor="var(--card-color)",
    font=dict(family="Inter", size=14)
    )

   
    st.info("Overview of choir performance and graduation trends")
    st.plotly_chart(fig1, use_container_width=True)
    st.divider()

    # ---------------- GRADUATION BY YEAR ----------------
    st.markdown(f"""
<div style="display:flex; align-items:center; gap:8px;">
    <div>{icons["performance"]}</div>
    <div style="font-size:32px; font-weight:600;">Graduation Trends by Year
</div>
</div>
""", unsafe_allow_html=True)

    year_stats = filtered_df.dropna(subset=["year_of_graduation"])
    year_stats = year_stats.groupby("year_of_graduation").size().reset_index(name="Count")

    fig2 = px.line(
        year_stats,
        x="year_of_graduation",
        y="Count",
        markers=True,
        title="Graduation Trends Over Years"
    )
    fig2.update_layout(
    plot_bgcolor="var(--card-color)",
    paper_bgcolor="var(--card-color)",
    font=dict(family="Inter", size=14)
    )

    st.plotly_chart(fig2, use_container_width=True)
    
    st.divider()
    

    # ---------------- RECENT GRADUATES ----------------
    st.markdown(f"""
<div style="display:flex; align-items:center; gap:8px;">
    <div>{icons["graduates"]}</div>
    <div style="font-size:32px; font-weight:600;">Recent Graduates</div>
</div>
""", unsafe_allow_html=True)

    recent = filtered_df.dropna(subset=["year_of_graduation"])
    recent = recent.sort_values("year_of_graduation", ascending=False).head(10)

    st.dataframe(
    recent,
    use_container_width=True,
    hide_index=True
   )
    # ---------------- SEARCH STUDENT ----------------
if menu == "Search Student":

    st.markdown(f"""
<div style="
    display: flex; 
    justify-content: center; 
    align-items: center; 
    padding: 20px; 
    width: 100%;
    border-radius:12px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.05);
">
    <div style="display: flex; align-items: center; gap: 12px;">
        <div>{icons["search"]}</div>
        <div style="font-size: 32px; font-weight: 600;">Smart Student Search</div>
    </div>
</div>
""", unsafe_allow_html=True)

    conn = connect_db()

    choir_df = pd.read_sql("SELECT * FROM choir_data", conn)
    grad_df = pd.read_sql("SELECT * FROM graduation_data", conn)

    merged = pd.merge(
        choir_df,
        grad_df,
        on="identification_no",
        how="left"
    )
    col1, col2 = st.columns(2)
    with col1: 
    # SEARCH BAR (GLOBAL)
     query = st.text_input("Enter Name or Identification Number")

    if query:

        result = merged[
            (merged["name_x"].str.contains(query, case=False, na=False)) |
            (merged["identification_no"].astype(str).str.contains(query, na=False))
        ]

        if result.empty:
            st.warning("No student found")
        else:
            st.success(f"Found {len(result)} result(s)")

            for _, row in result.iterrows():

                st.subheader(" Student Profile")

                col1, col2 = st.columns(2)

                with col1:
                    st.write("###  Choir Info")
                    st.write(f"**Name:** {row['name_x']}")
                    st.write(f"**Choir:** {row['choir']}")
                    st.write(f"**Gender:** {row['gender']}")
                    st.write(f"**ID:** {row['identification_no']}")

                with col2:
                    st.write("###  Education Info")

                    if pd.isna(row["year_of_graduation"]):
                        st.warning("Not yet graduated")
                    else:
                        st.write(f"**Institute:** {row['institute']}")
                        st.write(f"**Course:** {row['course_name']}")
                        st.write(f"**Duration:** {row['duration']}")
                        st.write(f"**Year of Graduation:** {row['year_of_graduation']}")
# ---------------- CHOIR ANALYTICS ----------------
elif menu == "Choir Analytics":

    st.markdown(f"""
<div style="
    display: flex; 
    justify-content: center; 
    align-items: center; 
    padding: 20px; 
    width: 100%;
    border-radius:12px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.05);
">
    <div style="display: flex; align-items: center; gap: 12px;">
        <div>{icons["analysis"]}</div>
        <div style="font-size: 32px; font-weight: 600;">Choir Analytics and Rankings</div>
    </div>
</div>
""", unsafe_allow_html=True)

    conn = connect_db()

    choir_df = pd.read_sql("SELECT * FROM choir_data", conn)
    grad_df = pd.read_sql("SELECT * FROM graduation_data", conn)

    merged = pd.merge(
        choir_df,
        grad_df,
        on="identification_no",
        how="left"
    )

    # ---------------- CALCULATIONS ----------------
    total_per_choir = merged.groupby("choir").size().reset_index(name="total_students")
    graduates_per_choir = merged.groupby("choir")["year_of_graduation"].apply(lambda x: x.notna().sum()).reset_index(name="graduates")

    stats = pd.merge(total_per_choir, graduates_per_choir, on="choir")

    # Graduation rate
    stats["graduation_rate"] = (stats["graduates"] / stats["total_students"]) * 100

    # Ranking
    stats = stats.sort_values(by="graduation_rate", ascending=False)
    stats["rank"] = range(1, len(stats) + 1)

    # ---------------- DISPLAY ----------------
    st.subheader(" Choir Rankings")

    st.dataframe(stats)

    # ---------------- BAR CHART ----------------
    import plotly.express as px

    fig = px.bar(
        stats,
        x="choir",
        y="graduation_rate",
        text=stats["graduation_rate"].round(1),
        title="Graduation Rate by Choir (%)"
    )

    st.plotly_chart(fig, use_container_width=True)
    # ---------------- EXPORT REPORTS ----------------
elif menu == "Export Reports":

    st.markdown(f"""
<div style="
    display: flex; 
    justify-content: center; 
    align-items: center; 
    padding: 20px; 
    width: 100%;
    border-radius:12px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.05);
">
    <div style="display: flex; align-items: center; gap: 12px;">
        <div>{icons["download"]}</div>
        <div style="font-size: 32px; font-weight: 600;">Export Data & Analytics</div>
    </div>
</div>
""", unsafe_allow_html=True)

    conn = connect_db()

    import pandas as pd

    choir_df = pd.read_sql("SELECT * FROM choir_data", conn)
    grad_df = pd.read_sql("SELECT * FROM graduation_data", conn)

    merged = pd.merge(
        choir_df,
        grad_df,
        on="identification_no",
        how="left"
    )

    st.subheader("Download Data")

    # ALL STUDENTS
    csv_all = convert_to_csv(merged)
    st.download_button(
        label="  All ",
        data=csv_all,
        file_name="all_students.csv",
        mime="text/csv"
    )

    # GRADUATES ONLY
    graduates = merged.dropna(subset=["year_of_graduation"])
    csv_grad = convert_to_csv(graduates)

    st.download_button(
        label=" Graduates",
        data=csv_grad,
        file_name="graduates.csv",
        mime="text/csv"
    )

    # CHOIR ANALYTICS
    stats = merged.groupby("choir").agg(
        total_students=("identification_no", "count"),
        graduates=("year_of_graduation", lambda x: x.notna().sum())
    ).reset_index()

    stats["graduation_rate"] = (stats["graduates"] / stats["total_students"]) * 100

    csv_stats = convert_to_csv(stats)

    st.download_button(
        label="Choir Analytics",
        data=csv_stats,
        file_name="choir_analytics.csv",
        mime="text/csv"
    )
# ---------------- USER MANAGEMENT ----------------
elif menu == "User Management":

    if st.session_state.get("role") != "admin":
        st.error(" Access denied")
        st.stop()
    conn = connect_db()
    c = conn.cursor()

    # ---------------- ADD USER ----------------
    col1, col2 = st.columns(2)
    with col1:
        st.subheader(" Add New User")

        new_username = st.text_input("Username")
        new_password = st.text_input("Password", type="password")
        role = st.selectbox("Role", ["admin", "viewer"])

        if st.button("Create User"):

            # clean input
            new_username_clean = new_username.strip().lower()

            # hash password properly
            hashed_password = hashlib.sha256(new_password.encode()).hexdigest()

            try:
                # check if user exists first (important fix)
                c.execute(
                    "SELECT * FROM users WHERE LOWER(TRIM(username)) = ?",
                    (new_username_clean,)
                )

                existing = c.fetchone()

                if existing:
                    st.error(" Username already exists")
                else:
                    c.execute(
                        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                        (new_username_clean, hashed_password, role)
                    )
                    conn.commit()
                    st.success(" User created successfully")

            except Exception as e:
             st.error(f" Error: {e}")

    st.divider()

    # ---------------- VIEW USERS ----------------
    st.subheader(" Existing Users")

    import pandas as pd
    users_df = pd.read_sql("SELECT id, username, role FROM users", conn)

    st.dataframe(users_df)

    st.divider()

    # ---------------- DELETE USER ----------------
    col1, col2 = st.columns(2)
    with col1:
        st.subheader(" Delete User")

        user_to_delete = st.selectbox(
            "Select User",
            users_df["username"]
        )

        if st.button("Delete User"):
            if user_to_delete == "admin":
                st.warning("⚠ Cannot delete default admin")
            else:
                c.execute("DELETE FROM users WHERE username=?", (user_to_delete,))
                conn.commit()
                st.success(" User deleted successfully")    
    col1, col2 = st.columns(2)
    with col1:
    #change password 
        st.divider()
        st.subheader("Change Admin Password")

        conn = connect_db()
        c = conn.cursor()

        # only show admin option if user is admin
        if st.session_state.get("role") == "admin":

            admin_new_password = st.text_input("New Admin Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")

            if st.button("Update Admin Password"):

                if admin_new_password != confirm_password:
                    st.error("❌ Passwords do not match")
                elif len(admin_new_password) < 4:
                    st.error("❌ Password too short")
                else:
                    hashed = hashlib.sha256(admin_new_password.encode()).hexdigest()

                    c.execute(
                        "UPDATE users SET password=? WHERE username=? AND role='admin'",
                        (hashed, "admin")
                    )

                    conn.commit()
                    st.success(" Admin password updated successfully")