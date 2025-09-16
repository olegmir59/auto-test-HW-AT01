import unittest
from main import add, subtract, multiply, divide, check_even,remainder


class TestMath(unittest.TestCase):
   def test_add(self):
       self.assertEqual(add(2, 5),7)
       self.assertNotEqual(add(3, 7), 9)

   def test_subtract(self):
       self.assertEqual(subtract(7, 4), 3)
       self.assertNotEqual(subtract(4, 2), 1)

   def test_multiply(self):
       self.assertNotEqual(multiply(2, 5), 12)
       self.assertEqual(multiply(3, 6), 18)

   def test_divide(self):
       self.assertNotEqual(divide(4, 2), 3)
       self.assertEqual(divide(20, 5), 4)


class TestCheckEven(unittest.TestCase):
       def test_check_even(self):
           self.assertTrue(check_even(2))
           self.assertTrue(check_even(6))
           self.assertTrue(check_even(220))

           self.assertFalse(check_even(1))
           self.assertFalse(check_even(3))
           self.assertFalse(check_even(57))


class TestRemainderFunction(unittest.TestCase):
    def test_positive_numbers(self):
        # Положительные числа
        self.assertEqual(remainder(10, 3), 1)
        self.assertEqual(remainder(15, 5), 0)
        self.assertEqual(remainder(100, 7), 2)

    def test_negative_numbers(self):
        # Отрицательные числа
        self.assertEqual(remainder(-10, 3), 2)
        self.assertEqual(remainder(10, -3), -2)
        self.assertEqual(remainder(-10, -3), -1)

    def test_zero_divisor(self):
        # Проверка деления на ноль
        with self.assertRaises(ZeroDivisionError):
            remainder(10, 0)

    def test_large_numbers(self):
        # Большие числа
        self.assertEqual(remainder(1000000, 3), 1)
        self.assertEqual(remainder(999999, 1000), 999)


if __name__ == '__main__':
   unittest.main()