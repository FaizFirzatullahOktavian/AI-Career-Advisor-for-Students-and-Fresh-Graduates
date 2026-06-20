# web.py

from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

import os
import shutil

from app.graph import graph
from app.cv_parser import extract_text_from_pdf
from app.database import (
    init_db,
    save_consultation,
    get_history,
    get_consultation_by_id
)
from app.chatbot import chat_with_ai, clear_chat_history, get_chat_history

# ==================================================
# FastAPI App
# ==================================================

app = FastAPI()

# ==================================================
# Init Database
# ==================================================

init_db()

# ==================================================
# Static Files
# ==================================================

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

# ==================================================
# Templates
# ==================================================

templates = Jinja2Templates(
    directory="templates"
)

# ==================================================
# Upload Folder
# ==================================================

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ==================================================
# Home Page
# ==================================================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "careers": None,
            "skill_gap": None,
            "match_score": None,
            "roadmap": None
        }
    )

# ==================================================
# Analyze Career
# ==================================================

@app.post("/analyze", response_class=HTMLResponse)
async def analyze(
    request: Request,
    major: str = Form(...),
    skills: str = Form(...),
    interest: str = Form(...),
    goal: str = Form(...),
    cv: UploadFile = File(None)
):
    try:
        cv_text = ""

        # ==========================================
        # Jika Upload CV
        # ==========================================

        if cv and cv.filename:
            pdf_path = os.path.join(UPLOAD_FOLDER, cv.filename)
            
            with open(pdf_path, "wb") as buffer:
                shutil.copyfileobj(cv.file, buffer)
            
            cv_text = extract_text_from_pdf(pdf_path)
            
            print("STEP 1: PDF uploaded")
            print("STEP 2: PDF extracted")

        # ==========================================
        # Jika Tidak Upload CV
        # ==========================================

        else:
            cv_text = f"""
            Jurusan: {major}
            Skill: {skills}
            Minat: {interest}
            Target Karier: {goal}
            """
            print("STEP 1: No CV uploaded")

        # ==========================================
        # Run LangGraph
        # ==========================================

        print("STEP 3: Running LangGraph")
        
        result = graph.invoke({
            "major": major,
            "skills": skills,
            "interest": interest,
            "goal": goal,
            "cv_text": cv_text,
            "memory": ""
        })

        print("STEP 4: LangGraph finished")

        careers = result.get("careers", "Tidak ada hasil.")
        skill_gap = result.get("skill_gap", "Tidak ada hasil.")
        match_score = result.get("match_score", "Tidak ada hasil.")
        roadmap = result.get("roadmap", "Tidak ada hasil.")

        # ==========================================
        # Simpan ke Database
        # ==========================================

        save_consultation(
            major,
            skills,
            interest,
            goal,
            careers,
            skill_gap,
            match_score,
            roadmap
        )

        print("STEP 5: Saved to database")

        # ==========================================
        # Return Result
        # ==========================================

        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "careers": careers,
                "skill_gap": skill_gap,
                "match_score": match_score,
                "roadmap": roadmap
            }
        )

    except Exception as e:
        print("ERROR:", str(e))
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "careers": f"Error: {str(e)}",
                "skill_gap": "",
                "match_score": "",
                "roadmap": ""
            }
        )

# ==================================================
# History Page
# ==================================================

@app.get("/history", response_class=HTMLResponse)
async def history_page(request: Request):
    history_data = get_history()
    return templates.TemplateResponse(
        request=request,
        name="history.html",
        context={"history": history_data}
    )

# ==================================================
# Detail Consultation
# ==================================================

@app.get("/history/{consultation_id}", response_class=HTMLResponse)
async def consultation_detail(request: Request, consultation_id: int):
    data = get_consultation_by_id(consultation_id)
    
    if not data:
        return HTMLResponse("<h2>Data tidak ditemukan</h2>", status_code=404)
    
    return templates.TemplateResponse(
        request=request,
        name="detail.html",
        context={"data": data}
    )

# ==================================================
# Chat Endpoints
# ==================================================

@app.post("/chat")
async def chat_endpoint(request: Request):
    """
    Endpoint untuk chat dengan AI
    """
    try:
        data = await request.json()
        message = data.get("message", "").strip()
        
        if not message:
            return JSONResponse({
                "response": "Silakan tulis pertanyaan Anda terlebih dahulu.",
                "status": "error"
            })
        
        # Dapatkan respons dari AI
        response = chat_with_ai(message)
        
        return JSONResponse({
            "response": response,
            "status": "success"
        })
        
    except Exception as e:
        print(f"Chat error: {str(e)}")
        return JSONResponse({
            "response": f"Maaf, terjadi kesalahan: {str(e)}",
            "status": "error"
        })

@app.post("/chat/clear")
async def clear_chat(request: Request):
    """
    Endpoint untuk menghapus riwayat chat
    """
    try:
        clear_chat_history()
        return JSONResponse({
            "status": "success",
            "message": "Riwayat chat berhasil dihapus"
        })
    except Exception as e:
        return JSONResponse({
            "status": "error",
            "message": str(e)
        })

@app.get("/chat/history")
async def get_chat_history_endpoint(request: Request):
    """
    Endpoint untuk mendapatkan riwayat chat
    """
    try:
        history = get_chat_history()
        return JSONResponse({
            "status": "success",
            "history": history
        })
    except Exception as e:
        return JSONResponse({
            "status": "error",
            "message": str(e)
        })

# ==================================================
# Run Server
# ==================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)