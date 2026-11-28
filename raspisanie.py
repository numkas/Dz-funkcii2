def format_time(hour, minute,a=":"):
    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        return "Ошибка времени"
    return f"{hour:02d}{a}{minute:02d}"#:02d задает 2 цифры, в случае если мы вводим одну то добавляет ноль
def lesson_label(subject, hour, minute):
    t = format_time(hour, minute)
    if t == "Ошибка времени":
        return t
    return subject +"-"+ t
#09:05
print(format_time(9, 5))
#14.30                   
print(format_time(14, 30, a ="."))  
#Информатика-08:15
print(lesson_label("Информатика", 8, 15))
#Ощибка
print(lesson_label("Математика", 25, 10)) 