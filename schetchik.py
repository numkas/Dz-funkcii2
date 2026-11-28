def make_counter(start=0, step=1):
    v = start
    def next_value():
        nonlocal v#Как я понял нонлокал нам нужен для работы с переменной в основном циули, чтобы  
#внутренняя функция не создавала новую и работала с нашей переменной в гловной функции
        v = v + step
        return v
    return next_value
a = make_counter()
print(a())  
print(a())   
print(a())  
b = make_counter(start=10, step=5)
print(b())  
print(b())  
print(a()) 