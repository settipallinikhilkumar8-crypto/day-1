Microsoft Windows [Version 10.0.26200.9711]
(c) Microsoft Corporation. All rights reserved.

C:\Users\navya\OneDrive\Documents\nikhil\OneDrive\Desktop\python day 1 practise\data python>
C:\Users\navya\OneDrive\Documents\nikhil\OneDrive\Desktop\python day 1 practise\data python>python
Python 3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>>
KeyboardInterrupt
>>> name = input("what is your name: ")
... age = int(input("enter your age: "))
... print(f"Hello {name}, you are {age} years old.")
...
what is your name: nikhil
enter your age: 18
Hello nikhil, you are 18 years old.
>>> @echo off
... set /p n1="Enter first number (n1): "
... set /p n2="Enter second number (n2): "
...
... set /a sum=n1+n2
... set /a diff=n1-n2
... set /a prod=n1*n2
... set /a quot=n1/n2
...
... echo.
... echo Addition: %sum%
... echo Subtraction: %diff%
... echo Multiplication: %prod%
... echo Division: %quot%
... pause
...
  File "<python-input-1>", line 1
    @echo off
          ^^^
SyntaxError: invalid syntax
>>>
>>> @echo off
... set /p n1="Enter first number (n1): "
... set /p n2="Enter second number (n2): "
...
... set /a sum=n1+n2
... set /a diff=n1-n2
... set /a prod=n1*n2
... set /a quot=n1/n2
...
... echo.
... echo Addition: %sum%
... echo Subtraction: %diff%
... echo Multiplication: %prod%
... echo Division: %quot%
...
  File "<python-input-3>", line 1
    @echo off
          ^^^
SyntaxError: invalid syntax
>>> @echo off
...
... set /p n1="Enter first number (n1): "
... set /p n2="Enter second number (n2): "
...
... set /a sum=n1+n2
... set /a diff=n1-n2
... set /a prod=n1*n2
...
... echo.
... echo Addition: %sum%
... echo Subtraction: %diff%
... echo Multiplication: %prod%
...
... if %n2%==0 (
...     echo Division: Cannot divide by zero
... ) else (
...     set /a quot=n1/n2
...     echo Division: %quot%
... )
...
... pause
...
  File "<python-input-4>", line 1
    @echo off
          ^^^
SyntaxError: invalid syntax
>>> @echo off
...
... set /p n1="Enter first number (n1): "
... set /p n2="Enter second number (n2): "
...
... set /a sum=n1+n2
... set /a diff=n1-n2
... set /a prod=n1*n2
...
... echo.
... echo Addition: %sum%
... echo Subtraction: %diff%
... echo Multiplication: %prod%
...
... if %n2%==0
...     (echo Division: Cannot divide by zero)
... else:
...    (set /a quot=n1/n2echo Division: %quot%)
...
... pause