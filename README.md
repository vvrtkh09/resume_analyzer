# Resume Analyzer API

เครื่องมือวิเคราะห์ Resume สำหรับตำแหน่ง AI & Data Solution Intern โดยใช้ Google Gemini LLM

## คุณสมบัติ

- อ่านและแยกข้อความจากไฟล์ PDF
- วิเคราะห์ Resume ใน 4 หมวดหมู่:
  - ประสบการณ์การศึกษา
  - ทักษะ
  - ความรู้
  - เครื่องมือที่ต้องใช้งาน
- ให้คะแนนและเหตุผลสำหรับแต่ละหมวดหมู่
- ส่งผลการวิเคราะห์ในรูปแบบ JSON

## การติดตั้ง

1. ติดตั้ง dependencies:
```bash
pip install -r requirements.txt
```

2. สร้างไฟล์ `.env` และเพิ่ม Gemini API Key:
   - คัดลอกไฟล์ `env_example.txt` เป็น `.env`
   - แก้ไขค่า `GEMINI_API_KEY` ในไฟล์ `.env`

```
GEMINI_API_KEY=your_api_key_here
```

คุณสามารถขอ API Key ได้ที่: https://makersuite.google.com/app/apikey

## การใช้งาน

### เริ่มต้น Server

```bash
python app.py
```

หรือใช้ uvicorn โดยตรง:
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

### ใช้งาน API

#### 1. ตรวจสอบสถานะ API
```bash
curl http://localhost:8000/
```

#### 2. วิเคราะห์ Resume
```bash
curl -X POST "http://localhost:8000/analyze" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@resume.pdf"
```

หรือใช้ Python:
```python
import requests

url = "http://localhost:8000/analyze"
files = {"file": open("resume.pdf", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

หรือใช้ไฟล์ `test_api.py`:
```bash
python test_api.py
```
(แก้ไข path ของไฟล์ PDF ในไฟล์ test_api.py ก่อนใช้งาน)

## โครงสร้าง Response

```json
{
  "overall_score": 85.5,
  "education_score": 90.0,
  "skills_score": 80.0,
  "knowledge_score": 85.0,
  "tools_score": 87.0,
  "education_analysis": "ผู้สมัครมีประสบการณ์การศึกษาในสาขาที่เกี่ยวข้อง...",
  "skills_analysis": "ทักษะการเขียนโปรแกรม Python อยู่ในระดับดี...",
  "knowledge_analysis": "มีความรู้พื้นฐานด้าน Machine Learning...",
  "tools_analysis": "มีความคุ้นเคยกับ Python libraries...",
  "overall_reasoning": "โดยรวมแล้วผู้สมัครมีความเหมาะสมกับตำแหน่ง...",
  "recommendations": [
    "ควรเพิ่มประสบการณ์ในการใช้ cloud platforms",
    "ควรมีโปรเจคที่แสดงทักษะ ML มากขึ้น"
  ]
}
```

## API Endpoints

### GET /
ตรวจสอบสถานะ API

### POST /analyze
วิเคราะห์ Resume จากไฟล์ PDF

**Parameters:**
- `file`: ไฟล์ PDF Resume (multipart/form-data)

**Response:**
- JSON object ที่มีคะแนนและผลการวิเคราะห์

## ข้อกำหนด

- Python 3.8+
- Google Gemini API Key
- ไฟล์ Resume ต้องเป็น PDF

## โครงสร้างโปรเจค

```
analyzer_resume/
├── app.py                 # FastAPI application
├── pdf_reader.py          # โมดูลสำหรับอ่าน PDF
├── resume_analyzer.py     # โมดูลสำหรับวิเคราะห์ Resume
├── test_api.py            # ตัวอย่างการใช้งาน API
├── requirements.txt       # Python dependencies
├── env_example.txt        # ตัวอย่างไฟล์ .env
├── .env                   # Environment variables (สร้างเอง)
└── README.md             # เอกสารนี้
```

