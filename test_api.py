"""
ตัวอย่างการใช้งาน Resume Analyzer API
"""
import requests
import json


def test_analyze_resume(pdf_path: str):
    """
    ทดสอบการวิเคราะห์ Resume
    
    Args:
        pdf_path: path ของไฟล์ PDF Resume
    """
    url = "http://localhost:8000/analyze"
    
    try:
        with open(pdf_path, 'rb') as f:
            files = {'file': (pdf_path, f, 'application/pdf')}
            response = requests.post(url, files=files)
        
        if response.status_code == 200:
            result = response.json()
            print("=" * 50)
            print("ผลการวิเคราะห์ Resume")
            print("=" * 50)
            print(f"\nคะแนนรวม: {result['overall_score']}/100")
            print(f"คะแนนประสบการณ์การศึกษา: {result['education_score']}/100")
            print(f"คะแนนทักษะ: {result['skills_score']}/100")
            print(f"คะแนนความรู้: {result['knowledge_score']}/100")
            print(f"คะแนนเครื่องมือ: {result['tools_score']}/100")
            
            print("\n" + "=" * 50)
            print("การวิเคราะห์โดยละเอียด")
            print("=" * 50)
            print(f"\nประสบการณ์การศึกษา:\n{result['education_analysis']}")
            print(f"\nทักษะ:\n{result['skills_analysis']}")
            print(f"\nความรู้:\n{result['knowledge_analysis']}")
            print(f"\nเครื่องมือ:\n{result['tools_analysis']}")
            
            print("\n" + "=" * 50)
            print("สรุปผลการวิเคราะห์")
            print("=" * 50)
            print(f"\n{result['overall_reasoning']}")
            
            print("\n" + "=" * 50)
            print("คำแนะนำ")
            print("=" * 50)
            for i, rec in enumerate(result['recommendations'], 1):
                print(f"{i}. {rec}")
            
            print("\n" + "=" * 50)
            print("JSON Response:")
            print("=" * 50)
            print(json.dumps(result, ensure_ascii=False, indent=2))
        
        else:
            print(f"เกิดข้อผิดพลาด: {response.status_code}")
            print(response.text)
    
    except FileNotFoundError:
        print(f"ไม่พบไฟล์: {pdf_path}")
    except requests.exceptions.ConnectionError:
        print("ไม่สามารถเชื่อมต่อกับ API ได้ กรุณาตรวจสอบว่า server กำลังทำงานอยู่")
    except Exception as e:
        print(f"เกิดข้อผิดพลาด: {str(e)}")


if __name__ == "__main__":
    pdf_path = "Varunthon.pdf"
    test_analyze_resume(pdf_path)

