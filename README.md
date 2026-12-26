# StudyHub
# 📚 StudyHub – Student Collaboration Platform

StudyHub is a student collaboration platform built with **FastAPI and Streamlit**. It allows students to create study groups, join communities, communicate with other students, share study materials, and get AI-powered study assistance.

## ✨ Features

- 👥 **Create Study Groups:** Create groups based on subjects and interests.
- 🔍 **Explore Groups:** Discover available study communities.
- 🤝 **Join Groups:** Become a member of different study groups.
- 💬 **Group Chat:** Communicate and discuss topics with group members.
- 📂 **Share Notes:** Upload and download study materials.
- 🤖 **AI Study Buddy:** Get explanations and assistance for study-related questions.
- 📝 **Activity Logging:** Track application activities and events.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| FastAPI | Backend API |
| Streamlit | Frontend |
| SQLite | Database |
| Groq API | AI Integration |
| Logging | Activity Tracking |

## 📁 Project Structure

```text
StudyHub/
│
├── main.py
├── frontend.py
├── database.py
├── logger.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── uploads/
└── logs/
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/StudyHub.git
```

### 2. Open Project Folder

```bash
cd StudyHub
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_groq_api_key
```

Add your own Groq API key.

### 7. Run the Backend

Open the first terminal:

```bash
python -m uvicorn main:app --reload
```

Backend API:

`http://127.0.0.1:8000`

API Documentation:

`http://127.0.0.1:8000/docs`

### 8. Run the Frontend

Open a second terminal:

```bash
python -m streamlit run frontend.py
```

Frontend:

`http://localhost:8501`

## 🔐 Security Note

- Keep your `.env` file private.
- Never upload API keys or secret credentials to GitHub.
- Use `.gitignore` to exclude sensitive and unnecessary files.

## 🚀 Future Improvements

- Student authentication and profiles.
- Private messaging.
- Group notifications.
- Improved file management.
- More AI-powered learning features.

## 👩‍💻 Author

**Maira Rehmat**

GitHub: [@MairaRehmat](https://github.com/MairaRehmat)

---

⭐ If you find this project interesting, feel free to explore and contribute!

**Built with Python ❤️ for collaborative learning.**
