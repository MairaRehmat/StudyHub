
import streamlit as st
import requests


# ---------------- CONFIGURATION ----------------

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="StudyHub | Shinobi Academy",
    page_icon="🍥",
    layout="wide"
)


# ---------------- SESSION STATE ----------------

if "student_name" not in st.session_state:
    st.session_state.student_name = ""

if "page" not in st.session_state:
    st.session_state.page = "Home"


# ---------------- NARUTO THEME CSS ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;500;600;700&family=Nunito:wght@400;600;700;800;900&display=swap');

.stApp {
    background:
        radial-gradient(circle at 85% 10%, #472016 0%, transparent 25%),
        radial-gradient(circle at 10% 80%, #24152c 0%, transparent 30%),
        #101116;
    color: #f5eee8;
    font-family: 'Nunito', sans-serif;
}

/* MAIN CONTENT */

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #17171d, #25140f);
    border-right: 2px solid #a84220;
}

[data-testid="stSidebar"] * {
    color: #fff1e8;
}

[data-testid="stSidebar"] h1 {
    color: #ff8735;
    font-family: 'Rajdhani', sans-serif;
    font-size: 35px;
    font-weight: 700;
}

[data-testid="stSidebar"] button {
    background: #292329 !important;
    color: white !important;
    border: 1px solid #553126 !important;
    border-radius: 10px !important;
    transition: 0.2s ease;
}

[data-testid="stSidebar"] button:hover {
    background: #a83d20 !important;
    border-color: #ff8735 !important;
}

/* HEADINGS */

h1, h2, h3 {
    font-family: 'Rajdhani', sans-serif !important;
    color: #ff914d !important;
    font-weight: 700 !important;
}

p, label, li {
    color: #eee4dd;
}

/* HERO */

.hero {
    background: linear-gradient(120deg, #311711, #1d1822, #17171d);
    border: 1px solid #a94c2b;
    border-left: 5px solid #ff792b;
    padding: 32px;
    border-radius: 18px;
    margin-bottom: 25px;
    box-shadow: 0 8px 30px #00000055;
}

.hero h1 {
    font-size: 45px;
    margin-bottom: 5px;
}

.hero p {
    color: #d9c5b9;
    font-size: 16px;
}

/* CARDS */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, #242127, #19191f);
    border: 1px solid #49332d !important;
    border-radius: 16px !important;
}

.group-card {
    background: linear-gradient(145deg, #292027, #19191f);
    border: 1px solid #713b2a;
    border-left: 4px solid #ff792b;
    border-radius: 15px;
    padding: 20px;
    margin: 12px 0;
    box-shadow: 0 5px 20px #00000033;
}

.group-card h4 {
    color: #ff994f;
}

.member-text {
    color: #c4aaa0;
    font-size: 13px;
}

/* BUTTONS */

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(100deg, #b84120, #f07829) !important;
    color: white !important;
    border: 1px solid #ff9a55 !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    transition: 0.2s ease;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: linear-gradient(100deg, #ed6429, #ff9a42) !important;
    box-shadow: 0 0 15px #ff762b66;
    transform: translateY(-2px);
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background-color: #24232b !important;
    color: white !important;
    border: 1px solid #69402f !important;
    border-radius: 10px !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #ff8735 !important;
}

/* METRICS */

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #292027, #19191f);
    border: 1px solid #70402d;
    border-radius: 14px;
    padding: 18px;
}

div[data-testid="stMetricLabel"] {
    color: #d5b8a9;
}

div[data-testid="stMetricValue"] {
    color: #ff914d;
}

/* CHAT */

div[data-testid="stChatMessage"] {
    background: #252129;
    border: 1px solid #5c382e;
    border-radius: 14px;
}

/* TABS */

button[data-baseweb="tab"] {
    color: #e9c6b4 !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #ff914d !important;
    border-bottom: 3px solid #ff792b !important;
}

/* DIVIDER */

hr {
    border-color: #513329;
}

/* CAPTIONS */

.stCaption {
    color: #c4aaa0 !important;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #c08c72;
    padding: 20px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- API FUNCTIONS ----------------

def get_groups():

    try:
        response = requests.get(
            f"{API_URL}/groups",
            timeout=5
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException:
        return None


def get_my_groups():

    groups = get_groups()

    if groups is None:
        return None

    return [
        group for group in groups
        if st.session_state.student_name in group["members"]
    ]


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("# 🍥 STUDYHUB")
    st.caption("HIDDEN LEAF STUDY ACADEMY")

    st.divider()

    st.markdown("### 🥷 Shinobi Profile")

    student_name = st.text_input(
        "Your Ninja Name",
        value=st.session_state.student_name,
        placeholder="Enter your name"
    )

    if student_name.strip():
        st.session_state.student_name = student_name.strip()

    st.divider()

    st.markdown("### 📜 Mission Board")

    pages = {
        "🏠 Home": "Home",
        "🔍 Explore Groups": "Explore Groups",
        "👥 My Groups": "My Groups",
        "💬 Group Space": "Group Space",
        "🤖 AI Study Buddy": "AI Study Buddy"
    }

    for label, page in pages.items():

        if st.button(label, use_container_width=True):
            st.session_state.page = page
            st.rerun()

    st.divider()

    st.caption("火影 — Believe in your learning!")
    st.caption("🍃 Hidden Leaf Village")


# ---------------- PROFILE CHECK ----------------

if not st.session_state.student_name:

    st.markdown("""
    <div class="hero">
        <h1>🍥 Welcome to StudyHub</h1>
        <p>Your Hidden Leaf Village for learning, teamwork and growth.</p>
        <p>Enter your Ninja Name in the sidebar to begin your journey.</p>
    </div>
    """, unsafe_allow_html=True)

    st.stop()


# ---------------- LOAD DATA ----------------

all_groups = get_groups()

if all_groups is None:

    st.error("Backend is not connected. Start FastAPI first.")

    st.code("python -m uvicorn main:app --reload")

    st.stop()

my_groups = get_my_groups()


# ==================================================
# HOME
# ==================================================

if st.session_state.page == "Home":

    st.markdown(f"""
    <div class="hero">
        <h1>🍥 Hey, {st.session_state.student_name}!</h1>
        <p>Welcome to the Hidden Leaf Study Village.</p>
        <p>Train your mind. Share your knowledge. Become stronger together.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    col1.metric("Available Communities", len(all_groups))
    col2.metric("My Communities", len(my_groups))
    col3.metric("Ninja Status", "Active 🥷")

    st.write("")

    st.markdown("## 🔥 Your Next Mission")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):
            st.markdown("### 🔍 Find Your Team")
            st.write("Discover study groups and meet fellow shinobi.")

            if st.button("Explore Communities", key="home_explore"):
                st.session_state.page = "Explore Groups"
                st.rerun()

        with st.container(border=True):
            st.markdown("### 🤖 Ask Your Sensei")
            st.write("Get help with difficult topics using AI.")

            if st.button("Open AI Assistant", key="home_ai"):
                st.session_state.page = "AI Study Buddy"
                st.rerun()

    with col2:

        with st.container(border=True):
            st.markdown("### 👥 Your Squad")
            st.write("Visit your joined study communities.")

            if st.button("My Communities", key="home_my"):
                st.session_state.page = "My Groups"
                st.rerun()

        with st.container(border=True):
            st.markdown("### 💬 Training Ground")
            st.write("Chat and share notes with your team.")

            if st.button("Open Group Space", key="home_space"):
                st.session_state.page = "Group Space"
                st.rerun()

    st.markdown("## 🍃 Your Active Communities")

    if my_groups:

        for group in my_groups[:3]:

            st.markdown(
                f"""
                <div class="group-card">
                    <h4>🍥 {group['name']}</h4>
                    <p>{group['subject']}</p>
                    <p class="member-text">
                        🥷 {group['member_count']} squad members
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

    else:

        st.info("Your squad is waiting! Join a study group to begin.")


# ==================================================
# EXPLORE GROUPS
# ==================================================

elif st.session_state.page == "Explore Groups":

    st.markdown("## 🔍 Explore the Hidden Leaf")
    st.write("Find your squad and start training together.")

    with st.expander("➕ Create Your Own Squad"):

        with st.form("create_group_form"):

            group_name = st.text_input(
                "Squad Name",
                placeholder="Example: Python Shinobi"
            )

            subject = st.text_input(
                "Training Subject",
                placeholder="Example: Programming"
            )

            create_button = st.form_submit_button(
                "Create Squad",
                use_container_width=True
            )

            if create_button:

                if not group_name.strip() or not subject.strip():

                    st.warning("Complete both fields first.")

                else:

                    try:

                        response = requests.post(
                            f"{API_URL}/create-group",
                            params={
                                "name": group_name,
                                "subject": subject,
                                "student_name": st.session_state.student_name
                            },
                            timeout=10
                        )

                        if response.ok:
                            st.success("Your squad has been created! 🍃")
                            st.rerun()
                        else:
                            st.error(response.text)

                    except requests.RequestException:
                        st.error("Backend connection failed.")

    st.divider()

    search = st.text_input(
        "🔎 Search Communities",
        placeholder="Search group or subject..."
    )

    filtered_groups = [
        group for group in all_groups
        if search.lower() in group["name"].lower()
        or search.lower() in group["subject"].lower()
    ]

    st.write(f"**{len(filtered_groups)} squads discovered**")

    if not filtered_groups:
        st.info("No squads found.")

    for group in filtered_groups:

        with st.container(border=True):

            col1, col2 = st.columns([4, 1])

            with col1:

                st.subheader(f"🍥 {group['name']}")
                st.write(f"📚 Subject: {group['subject']}")
                st.caption(f"🥷 {group['member_count']} members")

                if group["members"]:
                    st.caption(
                        "Squad: " + ", ".join(group["members"])
                    )

            with col2:

                is_member = (
                    st.session_state.student_name in group["members"]
                )

                if is_member:

                    st.success("Joined 🍃")

                else:

                    if st.button(
                        "Join Squad",
                        key=f"join_{group['id']}",
                        use_container_width=True
                    ):

                        try:

                            response = requests.post(
                                f"{API_URL}/join-group",
                                params={
                                    "group_id": group["id"],
                                    "student_name": st.session_state.student_name
                                },
                                timeout=10
                            )

                            if response.ok:
                                st.success("Welcome to the squad!")
                                st.rerun()
                            else:
                                st.error(response.text)

                        except requests.RequestException:
                            st.error("Connection failed.")


# ==================================================
# MY GROUPS
# ==================================================

elif st.session_state.page == "My Groups":

    st.markdown("## 👥 My Shinobi Squad")
    st.write("All the communities you have joined.")

    if not my_groups:

        st.info("You haven't joined a squad yet.")

        if st.button("Discover Squads"):
            st.session_state.page = "Explore Groups"
            st.rerun()

    else:

        st.write(f"**{len(my_groups)} active communities**")

        for group in my_groups:

            with st.container(border=True):

                st.subheader(f"🍥 {group['name']}")
                st.write(f"📚 {group['subject']}")
                st.caption(f"🥷 {group['member_count']} squad members")

                if st.button(
                    "Enter Training Ground",
                    key=f"open_{group['id']}"
                ):

                    st.session_state.selected_group = group["id"]
                    st.session_state.page = "Group Space"
                    st.rerun()


# ==================================================
# GROUP SPACE
# ==================================================

elif st.session_state.page == "Group Space":

    st.markdown("## 💬 Squad Training Ground")
    st.write("Chat, exchange knowledge and share study resources.")

    if not my_groups:

        st.info("Join a community first to enter its training ground.")

        if st.button("Explore Communities"):
            st.session_state.page = "Explore Groups"
            st.rerun()

    else:

        group_options = {
            f"{group['name']} ({group['subject']})": group["id"]
            for group in my_groups
        }

        selected_id = st.session_state.get("selected_group")

        selected_label = next(
            (
                label for label, group_id in group_options.items()
                if group_id == selected_id
            ),
            list(group_options.keys())[0]
        )

        selected_label = st.selectbox(
            "Choose Your Squad",
            list(group_options.keys()),
            index=list(group_options.keys()).index(selected_label)
        )

        group_id = group_options[selected_label]

        selected_group = next(
            group for group in my_groups
            if group["id"] == group_id
        )

        st.session_state.selected_group = group_id

        st.markdown(f"### 🍃 {selected_group['name']}")
        st.caption(
            f"{selected_group['subject']} · "
            f"{selected_group['member_count']} members"
        )

        chat_tab, resources_tab = st.tabs(
            ["💬 Squad Chat", "📁 Shared Scrolls"]
        )

        # ---------------- CHAT ----------------

        with chat_tab:

            st.markdown("### 💬 Team Discussion")
            st.caption("Messages automatically refresh every 3 seconds.")

            @st.fragment(run_every="3s")
            def group_chat():

                try:

                    response = requests.get(
                        f"{API_URL}/messages/{group_id}",
                        timeout=5
                    )

                    response.raise_for_status()
                    messages = response.json()

                    if messages:

                        for message in messages:

                            name = message["student_name"]
                            content = message["message"]

                            if name == st.session_state.student_name:

                                with st.chat_message("user"):
                                    st.markdown("**You 🍥**")
                                    st.write(content)

                            else:

                                with st.chat_message("assistant"):
                                    st.markdown(f"**{name} 🥷**")
                                    st.write(content)

                    else:

                        st.info("No messages yet. Start your squad discussion!")

                except requests.RequestException:
                    st.error("Unable to load messages.")

                st.divider()

                with st.form("send_message_form", clear_on_submit=True):

                    message_text = st.text_input(
                        "Your Message",
                        placeholder="Share your thoughts with your squad..."
                    )

                    send_button = st.form_submit_button("Send Message")

                    if send_button:

                        if message_text.strip():

                            try:

                                result = requests.post(
                                    f"{API_URL}/send-message",
                                    params={
                                        "group_id": group_id,
                                        "student_name": st.session_state.student_name,
                                        "message": message_text
                                    },
                                    timeout=10
                                )

                                if result.ok:
                                    st.rerun(scope="fragment")
                                else:
                                    st.error(result.text)

                            except requests.RequestException:
                                st.error("Message could not be sent.")

                        else:
                            st.warning("Write a message first.")

            group_chat()

        # ---------------- RESOURCES ----------------

        with resources_tab:

            st.markdown("### 📁 Shared Study Scrolls")

            st.write(
                "Upload PDFs and presentations for your squad members."
            )

            uploaded_file = st.file_uploader(
                "Choose your study material",
                type=["pdf", "ppt", "pptx"],
                key=f"upload_{group_id}"
            )

            if st.button(
                "Upload to Squad 🍃",
                key=f"upload_btn_{group_id}"
            ):

                if uploaded_file is None:

                    st.warning("Select a file first.")

                else:

                    try:

                        response = requests.post(
                            f"{API_URL}/upload-notes/{group_id}",
                            params={
                                "student_name": st.session_state.student_name
                            },
                            files={
                                "file": (
                                    uploaded_file.name,
                                    uploaded_file.getvalue(),
                                    uploaded_file.type
                                )
                            },
                            timeout=30
                        )

                        if response.ok:
                            st.success("Study material uploaded!")
                            st.rerun()
                        else:
                            st.error(response.text)

                    except requests.RequestException:
                        st.error("Upload failed.")

            st.divider()

            st.markdown("### 📚 Available Study Material")

            try:

                response = requests.get(
                    f"{API_URL}/notes/{group_id}",
                    timeout=10
                )

                response.raise_for_status()
                notes = response.json()

                if not notes:
                    st.info("No scrolls shared yet. Be the first!")

                for note in notes:

                    with st.container(border=True):

                        col1, col2 = st.columns([4, 1])

                        with col1:

                            st.markdown(f"📄 **{note['filename']}**")
                            st.caption(
                                f"Shared by {note['student_name']} · "
                                f"{note['uploaded_at']}"
                            )

                        with col2:

                            try:

                                download_response = requests.get(
                                    f"{API_URL}/download-note/{note['id']}",
                                    timeout=20
                                )

                                if download_response.ok:

                                    st.download_button(
                                        "Download",
                                        data=download_response.content,
                                        file_name=note["filename"],
                                        key=f"download_{note['id']}"
                                    )

                                else:
                                    st.error("File unavailable.")

                            except requests.RequestException:
                                st.error("Download failed.")

            except requests.RequestException:
                st.error("Could not load study resources.")


# ==================================================
# AI STUDY BUDDY
# ==================================================

elif st.session_state.page == "AI Study Buddy":

    st.markdown("## 🤖 Your AI Sensei")

    st.write(
        "Ask questions, understand concepts and improve your skills."
    )

    question = st.text_area(
        "Ask your Sensei",
        placeholder="Example: Explain Python loops with simple examples...",
        height=130
    )

    if st.button("Get My Answer 🔥", use_container_width=True):

        if not question.strip():

            st.warning("Enter a question first.")

        else:

            with st.spinner("Your Sensei is preparing an answer..."):

                try:

                    response = requests.post(
                        f"{API_URL}/ask-ai",
                        params={"question": question},
                        timeout=60
                    )

                    if response.ok:

                        answer = response.json()["answer"]

                        st.markdown("### 🍥 Your Answer")
                        st.markdown(answer)

                    else:
                        st.error(response.text)

                except requests.RequestException:
                    st.error("AI assistant is unavailable.")


# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div class="footer">
    🍃 STUDYHUB · HIDDEN LEAF STUDY ACADEMY 🍃
    <br>
    Believe in yourself. Never give up on learning.
    <br>
    Dattebayo! 🍥
</div>
""", unsafe_allow_html=True)
