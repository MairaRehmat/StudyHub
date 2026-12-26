
import os
import shutil
import uuid

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from dotenv import load_dotenv
from groq import Groq

from database import create_tables, connect_db
from logger import logger


# LOAD ENVIRONMENT VARIABLES
load_dotenv()

app = FastAPI(title="StudyHub")

# CREATE UPLOAD FOLDER
os.makedirs("uploads", exist_ok=True)

# CREATE DATABASE TABLES
create_tables()


# GROQ AI CLIENT
api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key) if api_key else None


# HOME
@app.get("/")
def home():
    return {"message": "Welcome to StudyHub!"}


# CREATE GROUP
@app.post("/create-group")
def create_group(name: str, subject: str, student_name: str):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO groups (name, subject) VALUES (?, ?)",
        (name, subject)
    )

    group_id = cursor.lastrowid

    # CREATOR AUTOMATICALLY JOINS GROUP
    cursor.execute(
        "INSERT INTO group_members (group_id, student_name) VALUES (?, ?)",
        (group_id, student_name)
    )

    conn.commit()
    conn.close()

    logger.info(f"Group created: {name}")

    return {"message": "Group created successfully", "group_id": group_id}


# GET ALL GROUPS
@app.get("/groups")
def get_groups():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM groups")
    groups = cursor.fetchall()

    result = []

    for group in groups:

        group_id, name, subject = group

        cursor.execute(
            "SELECT student_name FROM group_members WHERE group_id = ?",
            (group_id,)
        )

        members = [row[0] for row in cursor.fetchall()]

        result.append({
            "id": group_id,
            "name": name,
            "subject": subject,
            "members": members,
            "member_count": len(members)
        })

    conn.close()

    return result


# JOIN GROUP
@app.post("/join-group")
def join_group(group_id: int, student_name: str):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM groups WHERE id = ?", (group_id,))

    if not cursor.fetchone():
        conn.close()
        raise HTTPException(status_code=404, detail="Group not found")

    cursor.execute(
        "INSERT OR IGNORE INTO group_members (group_id, student_name) VALUES (?, ?)",
        (group_id, student_name)
    )

    conn.commit()
    conn.close()

    logger.info(f"{student_name} joined group {group_id}")

    return {"message": "You joined the group!"}


# SEND MESSAGE
@app.post("/send-message")
def send_message(group_id: int, student_name: str, message: str):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM group_members WHERE group_id = ? AND student_name = ?",
        (group_id, student_name)
    )

    if not cursor.fetchone():
        conn.close()
        raise HTTPException(status_code=403, detail="Join the group first")

    cursor.execute(
        "INSERT INTO messages (group_id, student_name, message) VALUES (?, ?, ?)",
        (group_id, student_name, message)
    )

    conn.commit()
    conn.close()

    logger.info(f"New message in group {group_id}")

    return {"message": "Message sent successfully"}


# GET GROUP MESSAGES
@app.get("/messages/{group_id}")
def get_messages(group_id: int):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT student_name, message FROM messages WHERE group_id = ? ORDER BY id",
        (group_id,)
    )

    messages = cursor.fetchall()

    conn.close()

    return [
        {"student_name": row[0], "message": row[1]}
        for row in messages
    ]


# UPLOAD GROUP NOTES
@app.post("/upload-notes/{group_id}")
def upload_notes(
    group_id: int,
    student_name: str,
    file: UploadFile = File(...)
):

    allowed_extensions = (".pdf", ".ppt", ".pptx")

    if not file.filename.lower().endswith(allowed_extensions):
        raise HTTPException(
            status_code=400,
            detail="Only PDF, PPT and PPTX files are allowed"
        )

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM groups WHERE id = ?", (group_id,))

    if not cursor.fetchone():
        conn.close()
        raise HTTPException(status_code=404, detail="Group not found")

    cursor.execute(
        "SELECT id FROM group_members WHERE group_id = ? AND student_name = ?",
        (group_id, student_name)
    )

    if not cursor.fetchone():
        conn.close()
        raise HTTPException(status_code=403, detail="Join the group first")

    note_id = str(uuid.uuid4())
    original_name = os.path.basename(file.filename)
    saved_name = note_id + "_" + original_name
    file_path = os.path.join("uploads", saved_name)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    cursor.execute(
        """
        INSERT INTO notes (group_id, student_name, filename, file_path)
        VALUES (?, ?, ?, ?)
        """,
        (group_id, student_name, original_name, file_path)
    )

    conn.commit()
    conn.close()

    logger.info(f"Note uploaded in group {group_id}")

    return {"message": "Notes uploaded successfully"}


# GET GROUP NOTES
@app.get("/notes/{group_id}")
def get_notes(group_id: int):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, student_name, filename, uploaded_at
        FROM notes
        WHERE group_id = ?
        ORDER BY id DESC
        """,
        (group_id,)
    )

    notes = cursor.fetchall()
    conn.close()

    return [
        {
            "id": row[0],
            "student_name": row[1],
            "filename": row[2],
            "uploaded_at": row[3]
        }
        for row in notes
    ]


# DOWNLOAD NOTE
@app.get("/download-note/{note_id}")
def download_note(note_id: int):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT filename, file_path FROM notes WHERE id = ?",
        (note_id,)
    )

    note = cursor.fetchone()
    conn.close()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    filename, file_path = note

    if not os.path.isfile(file_path):
        raise HTTPException(status_code=404, detail="File not found")

    return FileResponse(
        path=file_path,
        filename=filename
    )


# AI STUDY ASSISTANT
@app.post("/ask-ai")
def ask_ai(question: str):

    if not client:
        raise HTTPException(
            status_code=500,
            detail="Groq API key not found. Check your .env file."
        )

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a friendly study assistant. Explain topics in simple English with easy examples."
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        answer = response.choices[0].message.content

        return {"answer": answer}

    except Exception:
        logger.exception("AI assistant error")
        raise HTTPException(status_code=500, detail="AI assistant is unavailable")


