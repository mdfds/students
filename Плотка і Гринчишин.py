import os

FILE_NAME="students.txt"
students=[]
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:
                parts = [item.strip() for item in line.split(",") ]
                name= parts[0]
                grades=[int(x) for x in parts[1:]]
                students.append([name] + grades)
else:
    students = [
        ["Коч Айзбулек", 10, 9, 11, 8, 12, 10, 9, 11, 7, 10, 12, 9, 8, 11, 10, 9, 12, 10, 8, 11],
        ["Петренко Марія", 12, 11, 10, 9, 12, 10, 11, 8, 9, 12, 10, 11, 12, 9, 10, 11, 8, 12, 10, 9],
        ["Пантера Дарина", 8, 9, 7, 10, 11, 8, 9, 10, 7, 8, 11, 9, 10, 8, 7, 12, 9, 10, 8, 11],
        ["Мороз Анастасія", 11, 12, 10, 11, 9, 12, 10, 11, 12, 9, 10, 11, 12, 10, 9, 11, 12, 10, 11, 9],
        ["Лисенко Владислав", 9, 8, 10, 7, 9, 11, 8, 10, 9, 7, 12, 8, 10, 9, 11, 7, 8, 10, 9, 12],
        ["Кравченко Анна", 12, 10, 11, 12, 9, 10, 12, 11, 10, 12, 9, 11, 10, 12, 11, 9, 10, 12, 11, 10],
        ["Бойко Назар", 8, 10, 9, 7, 11, 8, 10, 9, 12, 7, 8, 10, 9, 11, 8, 10, 7, 9, 11, 8],
        ["Романенко Юлія", 10, 11, 12, 9, 10, 11, 12, 10, 9, 11, 12, 10, 11, 9, 12, 10, 11, 12, 9, 10],
        ["Гриценко Богдан", 7, 8, 9, 10, 8, 7, 11, 9, 10, 8, 7, 9, 11, 10, 8, 9, 7, 10, 11, 8],
        ["Тимошенко Катерина", 11, 10, 12, 9, 11, 10, 12, 11, 9, 10, 12, 11, 10, 9, 12, 11, 10, 12, 9, 11],
        ["Захарченко Ілля", 9, 8, 10, 11, 7, 9, 8, 12, 10, 11, 9, 8, 10, 7, 11, 9, 12, 8, 10, 9],
        ["Олійник Вероніка", 12, 11, 10, 12, 9, 11, 10, 12, 11, 9, 10, 12, 11, 10, 9, 12, 11, 10, 12, 9],
        ["Павленко Денис", 8, 9, 10, 7, 8, 11, 9, 10, 8, 7, 9, 12, 10, 8, 11, 9, 7, 10, 8, 11],
        ["Савченко Поліна", 10, 12, 11, 9, 10, 12, 11, 10, 9, 12, 11, 10, 12, 9, 11, 10, 12, 11, 9, 10],
        ["Клименко Роман", 7, 9, 8, 10, 11, 7, 9, 8, 10, 12, 7, 9, 11, 8, 10, 7, 9, 12, 8, 10],
        ["Левченко Вікторія", 11, 12, 10, 9, 11, 12, 10, 11, 9, 12, 10, 11, 12, 9, 10, 11, 12, 10, 9, 11],
        ["Дяченко Арсен", 9, 10, 8, 7, 11, 9, 10, 8, 12, 7, 9, 10, 8, 11, 9, 7, 10, 12, 8, 9],
        ["Кириленко Аліна", 12, 10, 11, 9, 12, 10, 11, 12, 9, 10, 11, 12, 10, 9, 11, 12, 10, 11, 9, 12],
        ["Марченко Єгор", 8, 7, 9, 10, 8, 11, 7, 9, 10, 8, 12, 7, 9, 11, 8, 10, 7, 9, 12, 8],
        ["Руденко Софія", 11, 10, 12, 9, 11, 12, 10, 11, 9, 12, 10, 11, 12, 9, 10, 11, 12, 10, 9, 11],
        ["Козак Матвій", 9, 8, 10, 7, 9, 11, 8, 10, 12, 7, 9, 8, 11, 10, 7, 9, 12, 8, 10, 11],
        ["Мазур Єлизавета", 12, 11, 10, 9, 12, 11, 10, 12, 9, 11, 10, 12, 11, 9, 10, 12, 11, 10, 9, 12],
        ["Кулик Тимур", 7, 8, 10, 9, 11, 7, 8, 10, 9, 12, 7, 11, 8, 10, 9, 7, 12, 8, 10, 11],
        ["Ткачук Валерія", 10, 11, 12, 9, 10, 12, 11, 10, 9, 12, 11, 10, 12, 9, 11, 10, 12, 11, 9, 10],
        ["Шаповал Кирило", 8, 9, 7, 10, 11, 8, 9, 12, 7, 10, 8, 9, 11, 7, 10, 8, 12, 9, 11, 7],
        ["Бондар Софія", 12, 10, 11, 9, 12, 10, 11, 12, 9, 10, 11, 12, 10, 9, 11, 12, 10, 11, 9, 12],
        ["Гаврилюк Максим", 9, 8, 10, 7, 11, 9, 8, 10, 12, 7, 9, 11, 8, 10, 7, 9, 12, 8, 10, 11],
        ["Яценко Дарина", 11, 12, 10, 9, 11, 12, 10, 11, 9, 12, 10, 11, 12, 9, 10, 11, 12, 10, 9, 11],
        ["Терещенко Олексій", 7, 9, 8, 10, 11, 7, 9, 12, 8, 10, 7, 9, 11, 8, 10, 12, 7, 9, 8, 11],
        ["Федоренко Марта", 12, 11, 10, 9, 12, 10, 11, 12, 9, 10, 11, 12, 10, 9, 11, 12, 10, 11, 9, 12],
        ["Назаренко Павло", 8, 10, 9, 7, 11, 8, 10, 9, 12, 7, 8, 11, 9, 10, 7, 8, 12, 9, 10, 11],
        ["Власенко Ірина", 10, 12, 11, 9, 10, 12, 11, 10, 9, 12, 11, 10, 12, 9, 11, 10, 12, 11, 9, 10],
        ["Остапенко Михайло", 9, 8, 7, 10, 11, 9, 8, 12, 7, 10, 9, 8, 11, 7, 10, 12, 8, 9, 11, 7],
        ["Білик Анастасія", 12, 10, 11, 9, 12, 10, 11, 12, 9, 10, 11, 12, 10, 9, 11, 12, 10, 11, 9, 12],
        ["Коч Богдан", 1, 2, 1, 1, 1, 8, 9, 1, 0, 7, 8, 1, 9, 0, 7, 2, 8, 9, 1, 1],
        ["Кравець Олександра", 11, 12, 10, 9, 11, 12, 10, 11, 9, 12, 10, 11, 12, 9, 10, 11, 12, 10, 9, 11],
        ["Гончар Назар", 7, 8, 9, 10, 11, 7, 8, 12, 9, 10, 7, 11, 8, 9, 10, 7, 12, 8, 11, 9],
        ["Ковальчук Емілія", 12, 11, 10, 9, 12, 11, 10, 12, 9, 11, 10, 12, 11, 9, 10, 12, 11, 10, 9, 12],
        ["Семенюк Остап", 9, 8, 10, 7, 11, 9, 8, 12, 10, 7, 9, 11, 8, 10, 7, 9, 12, 8, 11, 10],
        ["Литвин Дарина", 10, 12, 11, 9, 10, 12, 11, 10, 9, 12, 11, 10, 12, 9, 11, 10, 12, 11, 9, 10]
    ]
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for student in students:
            line=", ".join(str(item) for item in students)
            file.write(line + "/n")




merget_dict = {}
duplicates_found = False
for student in students: 
    name = student[0]
    grades = student[1:]
    if name in merged_dict:
        merged_dict[name].extend(grades)
        duplicates_found=True
    else:
        merged_dict[name] = grades
students = [ [name] + grdaes for name, grades in merged_dict.items() ]



if duplicates_found:
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for student in students:
            line = ", ".join(str(item) for item in student)
            file.write(line + "\n")
    print("Дублікати знайдено, оцінки об'єднано, а файл оновлено")
else:
    print("Дублікатів не знайдено")






read= (input ('Чи є новий студент? '))
while read=='Так':
    student_temp=[]
    student = input ("Введіть ім'я:").strip
    student_temp.append(student)
    text= input('Введіть оцфнки через "," ')
    numbers= [int(x) for x in text.split(",") if x.strip() ]
    student_temp.extend(numbers)
    students.append(student_temp)
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        line= ", ".join(str(item) for item in student_temp)
        file.write(line = "\n")
    Read= (input ('Чи є ще студент? (enter-no)(any other-yes)'))
print("\nСписок усіх учнів")
#тут щупинився


for student in students:
    print(student)
print("-" * 30)



for student in students:
    if student[0] == search_name:
        grades = student[1:]
        print(f"учень: {student[0]}")
        if grades:
            grades_str= ", ".join(str(g) for g in grades)
            average = sum(grades) / len(grades)
            print(f"Оцінки: {grades_str}")
            print(f"Середній бал: {round(average, 2)}")
        else:
            print("Оцінок ще немає")
        found = True
        break

if not found:
    print("Учня не знайдено")

Read = bool(input ("Чи є новий студент"))

    
    average=0
    suma=0
    count=0
    for item in student:
        if isinstance(item, (int, float)):
            suma+=item
            count+=1
        else:
            print(f"Учень: {item}", end=' ')
    print(f"Середній бал: {suma/count}")







if not found:
    print("Учня не знайдено")
Read=bool(input ('Чи є новий студент? '))
while Read:
    student_temp=[]
    text=[]
    student = input ("Введіть ім'я:")
    student_temp.append(student)
    text= input('Введіть оцфнки через "," ')
    numbers= [int(x) for x in text.split(",")]
    student_temp.extend(numbers)
    students.append(student_temp)
    Read=bool(input ('Чи є новий студент? '))
for student in students:
    average=0
    suma=0
    count=0
    for item in student:
        if isinstance(item, (int, float)):
            suma+=item
            count+=1
        else:
            print(f"Учень: {item}", end=' ')
    print(f"Середній бал: {suma/count}")



search_name = input("Введіть прізвище та ім'я учня: ")
found = False

for student in students:
    if student[0] == search_name:
        math_grade = student[1]
        cs_grade = student[2]
        physics_grade = student[3]

        average = (math_grade + cs_grade + physics_grade) / 3

        print(f"Учень: {student[0]}")
        print(f"Оцінки: математика — {math_grade},")
        print(f"інформатика — {cs_grade}, фізика — {physics_grade}")
        print(f"Середній бал: {round(average, 2)}")

        found = True
        break

