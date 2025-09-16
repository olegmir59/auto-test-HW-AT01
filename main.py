def add(a, b):
   return a + b


def subtract(a, b):
   return a - b


def multiply(a, b):
   return a * b


def divide(a, b):
   if b == 0:
      raise ZeroDivisionError("Деление на ноль недопустимо.")
   return a / b


def check_even(number):
   return number % 2 == 0


def remainder(dividend, divisor):
   """
   Функция вычисляет остаток от целочисленного деления dividend на divisor.
   :param dividend: Число, которое делится.
   :param divisor: Число, на которое производится деление.
   :return: Остаток от деления, либо исключение ZeroDivisionError при делении на ноль.
   """
   if divisor == 0:
      raise ZeroDivisionError("Деление на ноль недопустимо.")
   return dividend % divisor

