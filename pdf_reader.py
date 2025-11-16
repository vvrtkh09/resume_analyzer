import PyPDF2


class PDFReader:
    """คลาสสำหรับอ่านและแยกข้อความจากไฟล์ PDF"""
    
    def extract_text(self, pdf_path: str) -> str:
        """
        อ่านข้อความทั้งหมดจากไฟล์ PDF
        
        Args:
            pdf_path: path ของไฟล์ PDF
        
        Returns:
            ข้อความที่อ่านได้จาก PDF
        """
        text = ""
        
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                # อ่านข้อความจากทุกหน้า
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text += page.extract_text() + "\n"
        
        except Exception as e:
            raise Exception(f"ไม่สามารถอ่านไฟล์ PDF ได้: {str(e)}")
        
        return text.strip()

