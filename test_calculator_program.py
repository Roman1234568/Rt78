import pytest
from calculate.calculator_program import calculate

def test_calculate_addition():
    assert calculate(1, 1, '+') == 2

def test_calculate_division():
    assert calculate(8, 2, '/') == 4

def test_calculate_unknown_operation():
    assert calculate(5, 5, 'unknown') == "Неизвестная операция."

'''
Задача. В настоящий момент реализовано три unit-теста
Проверяется корректность работы калькулятора для действий сложения, деления и неизвестной операции
Необходимо, как минимум, добавить тесты для следующих операций:
1. Вычитание
2. Умножение
Но будет круто, если ты сможешь придумать и добавить дополнительные тесты
'''
def test_calculate_1():
    assert calculate(5, 3, '-') == 2
    assert calculate(0, 7, '-') == -7
    assert calculate(-2, -3, '-') == 1

def test_calculate_2():
    assert calculate(4, 5, '*') == 20
    assert calculate(0, 100, '*') == 0
    assert calculate(-3, 7, '*') == -21
    assert calculate(2.5, 4, '*') == 10.0


def test_calculate_3():
    assert calculate(10, 0, '/') == "Ошибка: Деление на ноль."

def test_calculate_4():
    assert calculate(-5, -3, '+') == -8
    assert calculate(-5, 3, '+') == -2

def test_calculate_5():
    assert calculate(-8, 2, '/') == -4.0
    assert calculate(8, -2, '/') == -4.0
    assert calculate(-8, -2, '/') == 4.0

def test_calculate_6():
    assert calculate(0, 0, '+') == 0
    assert calculate(0, 5, '-') == -5
    assert calculate(5, 0, '*') == 0
    assert calculate(0, 5, '/') == 0.0

