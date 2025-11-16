from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import tempfile

from resume_analyzer import ResumeAnalyzer
from pdf_reader import PDFReader

load_dotenv()

app = FastAPI(title="Resume Analyzer API", version="1.0.0")

# Job Description สำหรับตำแหน่ง AI & Data Solution Intern
JOB_DESCRIPTION = """
ตำแหน่ง: AI & Data Solution Intern

ความรับผิดชอบ:
- พัฒนาและทดสอบโมเดล AI/ML สำหรับการแก้ปัญหาทางธุรกิจ
- วิเคราะห์ข้อมูลและสร้าง insights ที่มีประโยชน์
- ทำงานร่วมกับทีมในการพัฒนา data solutions
- เขียนและทดสอบโค้ดสำหรับ data processing และ model training

ทักษะที่ต้องการ:
- ความรู้พื้นฐานด้าน Machine Learning และ Data Science
- ทักษะการเขียนโปรแกรม Python
- ความรู้เกี่ยวกับ libraries เช่น pandas, numpy, scikit-learn, tensorflow/pytorch
- ความรู้พื้นฐานด้าน SQL และ database
- ทักษะการวิเคราะห์ข้อมูลและการสร้าง visualization
- ความรู้เกี่ยวกับ cloud platforms (AWS, GCP, Azure) จะเป็นข้อได้เปรียบ

เครื่องมือที่ต้องใช้งาน:
- Python, Jupyter Notebook
- Git/GitHub
- SQL databases
- Data visualization tools (matplotlib, seaborn, plotly)
- Cloud platforms (optional)

คุณสมบัติ:
- กำลังศึกษาหรือจบการศึกษาในสาขาที่เกี่ยวข้อง (Computer Science, Data Science, Engineering, หรือสาขาที่เกี่ยวข้อง)
- มีประสบการณ์หรือโปรเจคที่เกี่ยวข้องกับ AI/ML/Data Science
- มีความสนใจและความกระตือรือร้นในการเรียนรู้เทคโนโลยีใหม่ๆ
"""


class AnalysisResult(BaseModel):
    overall_score: float
    education_score: float
    skills_score: float
    knowledge_score: float
    tools_score: float
    education_analysis: str
    skills_analysis: str
    knowledge_analysis: str
    tools_analysis: str
    overall_reasoning: str
    recommendations: list[str]


@app.get("/")
async def root():
    return {"message": "Resume Analyzer API", "version": "1.0.0"}


@app.post("/analyze", response_model=AnalysisResult)
async def analyze_resume(file: UploadFile = File(...)):
    """
    วิเคราะห์ Resume จากไฟล์ PDF
    
    Args:
        file: ไฟล์ PDF Resume
    
    Returns:
        JSON response ที่มีคะแนนและผลการวิเคราะห์
    """
    # ตรวจสอบว่าเป็นไฟล์ PDF หรือไม่
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="ไฟล์ต้องเป็น PDF เท่านั้น")
    
    # ตรวจสอบ API key
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=500, 
            detail="กรุณาตั้งค่า GEMINI_API_KEY ในไฟล์ .env"
        )
    
    try:
        # อ่านไฟล์ PDF
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_file_path = tmp_file.name
        
        # อ่านข้อความจาก PDF
        pdf_reader = PDFReader()
        resume_text = pdf_reader.extract_text(tmp_file_path)
        
        # ลบไฟล์ชั่วคราว
        os.unlink(tmp_file_path)
        
        if not resume_text or len(resume_text.strip()) < 50:
            raise HTTPException(
                status_code=400, 
                detail="ไม่สามารถอ่านข้อความจาก PDF ได้ หรือไฟล์ว่างเปล่า"
            )
        
        # วิเคราะห์ Resume
        analyzer = ResumeAnalyzer(api_key=api_key)
        result = analyzer.analyze(resume_text, JOB_DESCRIPTION)
        
        return JSONResponse(content=result)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"เกิดข้อผิดพลาด: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

