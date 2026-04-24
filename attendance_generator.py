import pandas as pd
from fpdf import FPDF

def read_student_data(file_path):
    # Load the Excel file
    df = pd.read_excel(file_path)
    return df

def calculate_grade_level(birth_date):
    # Assume the birth date is in the format YYYY-MM-DD
    birth_year = pd.to_datetime(birth_date).year
    # Grade level calculation
    return 2026 - birth_year

def generate_attendance_sheet(students, attendance_dates):
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "2026년 2차시 동래미래 아카데미 [기초반] 슥샥 디지털드로잉 2교시", 0, 1, 'C')
    
    pdf.ln(10) # line break
    
    # Header
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(60, 10, '학생명, 학교명 학년', 1)
    
    for date in attendance_dates:
        pdf.cell(20, 10, date, 1)
    
    pdf.ln()
    
    # Student rows
    pdf.set_font("Arial", '', 12)

    for index, student in students.iterrows():
        grade_level = calculate_grade_level(student['birth_date'])
        student_info = f"{student['name']}, {student['school']} {grade_level}"
        pdf.cell(60, 10, student_info, 1)
        
        for date in attendance_dates:
            pdf.cell(20, 10, '', 1)  # Placeholder for attendance status
        
        pdf.ln()
        
    pdf.output("attendance_sheet.pdf")

if __name__ == "__main__":
    students_data_file = "students.xlsx"  # Path to the Excel file
    attendance_dates = ["5/9", "5/16", "5/23", "5/30", "6/13", "6/20", "6/27"]

    students = read_student_data(students_data_file)
    generate_attendance_sheet(students, attendance_dates)