# Если библиотека requests не установлена:
# pip install requests

import requests
import inspect

# Вывод справочной информации о модуле requests
help(requests)

# Вывод имени текущего модуля
print(__name__)

# Определение типа объектов
print(type(10))
print(type("Hello"))

# Вывод всех методов и атрибутов класса str
print(dir(str))

# Проверка наличия метода upper у класса str
print(hasattr(str, "upper"))

# Получение метода upper
print(getattr(str, "upper"))

# Попытка получить несуществующий атрибут test
# Если его нет, вернется None
print(getattr(str, "test", None))

# Проверка, можно ли вызвать объект
print(callable(print))
print(callable(10))

# Проверка наследования классов
print(issubclass(bool, int))

# Проверка принадлежности объекта классу
print(isinstance(True, bool))
print(isinstance(True, int))

# Проверка, является ли объект модулем
print(inspect.ismodule(inspect))

# Проверка, является ли объект классом
print(inspect.isclass(str))

# Проверка, является ли объект функцией Python
print(inspect.isfunction(print))

# Проверка, является ли объект встроенной функцией
print(inspect.isbuiltin(print))