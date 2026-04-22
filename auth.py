import streamlit as st
import hashlib
from database import connect_db
import base64

def get_base64(image_path):
    with open(image_path, "rb") as img:
        data = base64.b64encode(img.read()).decode()
    ext = image_path.split(".")[-1]
    return data, ext
img1, ext1 = get_base64("assets/mfl5.jpeg")
img2, ext2 = get_base64("assets/mfl2.jpg")
img3, ext3 = get_base64("assets/mfl3.jpg")

# 🔒 HASH FUNCTION
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def login():

    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if st.session_state.logged_in:
        return True
    
    
    st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;700&display=swap');
<h1 style="font-family: Inter;">TEST FONT</h1>
html, body, .stApp,
.stApp *, 
p, span, div, label, input, textarea {{
    font-family: 'Inter', sans-serif !important;
}}

.stApp {{
    background: transparent !important;
}}

.block-container {{
    background: var(--card-color);
}}
/* INPUTS */
.stTextInput input, .stPasswordInput input {{
    font-family: 'Inter', sans-serif !important;
    background: var(--card-color);
}}

/* LABELS */
.stTextInput label, .stPasswordInput label {{
    font-family: 'Inter', sans-serif !important;
}}

/* BUTTON */
.stButton>button {{
    font-family: 'Inter', sans-serif !important;
}}
/* REMOVE ALL BACKGROUNDS */
.stApp {{
    background: transparent !important;
}}

.block-container {{
    background: transparent !important;
}}

/* SLIDESHOW */
.slideshow {{
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    z-index: -2;
}}

.slideshow img {{
    position: absolute;
    width: 100%;
    height: 100%;
    object-fit: cover;
    opacity: 0;
    animation: fade 15s infinite;
}}

@keyframes fade {{
    0% {{ opacity: 0; }}
    10% {{ opacity: 1; }}
    30% {{ opacity: 1; }}
    40% {{ opacity: 0; }}
    100% {{ opacity: 0; }}
}}

.slideshow img:nth-child(1) {{ animation-delay: 0s; }}
.slideshow img:nth-child(2) {{ animation-delay: 5s; }}
.slideshow img:nth-child(3) {{ animation-delay: 10s; }}

.overlay {{
    position: fixed;
    top:0;
    left:0;
    width:100%;
    height:100%;
    background: rgba(0,0,0,0.4);
    z-index: -1;
}}
/* LOGIN CARD */
.login-card {{
    background:  var(--card-color);;
    padding: 40px 30px;
    border-radius: 18px;
    backdrop-filter: blur(18px);
    box-shadow: 0px 10px 40px rgba(0,0,0,0.6);
   
}}

/* INPUT LABELS */
.stTextInput label, .stPasswordInput label {{
    color: var(--text-color); !important;
    font-weight: 600 !important;
    font-family: 'Roboto', sans-serif !important;
}}

/* INPUT FIELDS */
.stTextInput input, .stPasswordInput input {{
    background-color:  var(--card-color); !important;
    border-radius: 10px !important;
    color: var(--text-color); !important;
    font-family: 'Roboto', sans-serif !important;
}}

/* BUTTON */
.stButton>button {{
    width: 100%;
    background: linear-gradient(90deg, #2563eb, #1d4ed8);
    color: white;
    font-weight: 700;
    border-radius: 10px;
    height: 45px;
    font-family: 'Roboto', sans-serif !important;
}}

.stButton>button:hover {{
    background: linear-gradient(90deg, #1d4ed8, #1e40af);
}}
</style>

<div class="slideshow">
    <img src="data:image/{ext1};base64,{img1}">
    <img src="data:image/{ext2};base64,{img2}">
    <img src="data:image/{ext3};base64,{img3}">
</div>

<div class="overlay"></div>

""", unsafe_allow_html=True)
    # layout

    col1, col2, col3 = st.columns([2, 1, 2])
    
    with col2:
       

        # ✅ LOGO
        st.markdown("""
        <div style="text-align:center; margin-bottom:10px;">
            <img src="data:image/png;base64,{logo}" style="
                width:120px;
                height:50px;
                border-radius:12px;
                border-radius: 30%;
                transform: translateY(-5px);
            ">
        </div>
        """.format(logo=get_base64("assets/logo.png")[0]), unsafe_allow_html=True)

        st.markdown("""
        <h2 style='
            text-align:center;
            white-space: nowrap;
            color:white;
            margin-bottom:10px;
        '>
        MFL Choir Archive
        </h2>
        """, unsafe_allow_html=True)

        st.markdown("""
        <h2 style='
            text-align:center;
            white-space: nowrap;
            color:white;
            margin-bottom:5px;
            font-size: 24px;
        '>
        Login
        </h2>
        """, unsafe_allow_html=True)

        with st.form("login_form"):

            username = st.text_input("Username")
            password = st.text_input("Password",type="password")

            submitted = st.form_submit_button("Login")

            if submitted:
                conn = connect_db()
                c = conn.cursor()

                hashed = hash_password(password)

                c.execute(
                    "SELECT * FROM users WHERE username=? AND password=?",
                    (username, hashed)
                )

                user = c.fetchone()

                if user:
                    st.session_state.logged_in = True
                    st.session_state.role = user[3]
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid credentials")
    return False