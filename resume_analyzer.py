import google.generativeai as genai
import json
from typing import Dict, Any


class ResumeAnalyzer:
    """คลาสสำหรับวิเคราะห์ Resume โดยใช้ Gemini LLM"""
    
    def __init__(self, api_key: str):
        """
        เริ่มต้น Resume Analyzer
        
        Args:
            api_key: Google Gemini API key
        """
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')
    
    def analyze(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        """
        วิเคราะห์ Resume เปรียบเทียบกับ Job Description
        
        Args:
            resume_text: ข้อความจาก Resume
            job_description: Job Description
        
        Returns:
            Dictionary ที่มีผลการวิเคราะห์และคะแนน
        """
        prompt = self._create_analysis_prompt(resume_text, job_description)
        
        try:
            response = self.model.generate_content(prompt)
            result_text = response.text
            
            result_json = self._parse_response(result_text)
            
            return result_json
        
        except Exception as e:
            raise Exception(f"เกิดข้อผิดพลาดในการวิเคราะห์: {str(e)}")
    
    def _create_analysis_prompt(self, resume_text: str, job_description: str) -> str:
        """สร้าง prompt สำหรับ Gemini LLM"""
        prompt = f"""
คุณเป็นผู้เชี่ยวชาญในการวิเคราะห์ Resume และจับคู่กับตำแหน่งงาน

โปรดวิเคราะห์ Resume ต่อไปนี้เปรียบเทียบกับ Job Description ที่ให้มา:

=== RESUME ===
{resume_text}

=== JOB DESCRIPTION ===
{job_description}

โปรดวิเคราะห์และให้คะแนนใน 4 หมวดหมู่ต่อไปนี้ (แต่ละหมวดให้คะแนน 0-100):

1. ประสบการณ์การศึกษา (Education Experience)
   - ระดับการศึกษา
   - สาขาที่เกี่ยวข้อง
   - โปรเจคหรือผลงานที่เกี่ยวข้อง

2. ทักษะ (Skills)
   - ทักษะการเขียนโปรแกรม
   - ทักษะด้าน AI/ML/Data Science
   - ทักษะอื่นๆ ที่เกี่ยวข้อง

3. ความรู้ (Knowledge)
   - ความรู้ด้าน Machine Learning
   - ความรู้ด้าน Data Science
   - ความรู้ด้านการวิเคราะห์ข้อมูล

4. เครื่องมือที่ต้องใช้งาน (Tools)
   - Python และ libraries ที่เกี่ยวข้อง
   - SQL และ databases
   - Git/GitHub
   - Data visualization tools
   - Cloud platforms

โปรดส่งผลการวิเคราะห์ในรูปแบบ JSON ตามโครงสร้างต่อไปนี้:

{{
    "overall_score": <คะแนนรวม 0-100>,
    "education_score": <คะแนนประสบการณ์การศึกษา 0-100>,
    "skills_score": <คะแนนทักษะ 0-100>,
    "knowledge_score": <คะแนนความรู้ 0-100>,
    "tools_score": <คะแนนเครื่องมือ 0-100>,
    "education_analysis": "<การวิเคราะห์และเหตุผลของคะแนนประสบการณ์การศึกษา>",
    "skills_analysis": "<การวิเคราะห์และเหตุผลของคะแนนทักษะ>",
    "knowledge_analysis": "<การวิเคราะห์และเหตุผลของคะแนนความรู้>",
    "tools_analysis": "<การวิเคราะห์และเหตุผลของคะแนนเครื่องมือ>",
    "overall_reasoning": "<สรุปผลการวิเคราะห์โดยรวมและเหตุผลของคะแนนรวม>",
    "recommendations": [
        "<คำแนะนำข้อที่ 1>",
        "<คำแนะนำข้อที่ 2>",
        "<คำแนะนำข้อที่ 3>"
    ]
}}

สำคัญ: 
- ให้ตอบเฉพาะ JSON เท่านั้น ไม่ต้องมีข้อความอื่น
- ใช้ภาษาไทยในการวิเคราะห์และให้เหตุผล
- ให้คะแนนอย่างยุติธรรมตามความเหมาะสม
- ให้เหตุผลที่ชัดเจนและเป็นประโยชน์
"""
        return prompt
    
    def _parse_response(self, response_text: str) -> Dict[str, Any]:
        """แปลงผลลัพธ์จาก LLM เป็น JSON"""
        # ลบ markdown code blocks ถ้ามี
        text = response_text.strip()
        if text.startswith("```json"):
            text = text[7:]
        elif text.startswith("```"):
            text = text[3:]
        
        if text.endswith("```"):
            text = text[:-3]
        
        text = text.strip()
        
        try:
            result = json.loads(text)
            
            # ตรวจสอบว่ามีฟิลด์ที่จำเป็นครบหรือไม่
            required_fields = [
                "overall_score", "education_score", "skills_score", 
                "knowledge_score", "tools_score", "education_analysis",
                "skills_analysis", "knowledge_analysis", "tools_analysis",
                "overall_reasoning", "recommendations"
            ]
            
            for field in required_fields:
                if field not in result:
                    raise ValueError(f"ขาดฟิลด์: {field}")
            
            return result
        
        except json.JSONDecodeError as e:
            raise Exception(f"ไม่สามารถแปลงผลลัพธ์เป็น JSON ได้: {str(e)}\nResponse: {response_text[:500]}")
        except ValueError as e:
            raise Exception(str(e))

