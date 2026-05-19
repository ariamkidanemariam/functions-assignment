def average(backend,frontend,design):
    average_calculation=(backend + frontend + design)/3
    return average_calculation


def grade_range(average):
    if average >=80 and average <= 100:
        return "A"
    elif average >=70 and average <= 79:
        return "B"
    elif average >= 60 and average <= 69:
        return "C"
    elif average >= 50 and average <= 59:
        return "D"
    else :
        return "F"


def student_report(name, backend,frontend, design, average,grade):
    report={"Name":name, "Backend":backend, "Frontend": frontend, "Design":design, "Average": average, "Grade": grade}
    return report

name=input("Enter student name: ")
backend= int(input("Enter Backend marks: "))
frontend= int(input("Enter Frontend marks: "))
design= int(input("Enter Design marks: "))


average_mark = average(backend, frontend, design)
student_grade = grade_range(average_mark)
result_report = student_report(name, backend,frontend, design, average_mark,student_grade)


print(result_report)