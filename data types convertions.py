Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#int
int(4)
4
int(7.8)
7
int("hi")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int("hi")
ValueError: invalid literal for int() with base 10: 'hi'
int(4+8j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(4+8j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(true)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
int(false)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    int(false)
NameError: name 'false' is not defined. Did you mean: 'False'?
int(TRUE)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    int(TRUE)
NameError: name 'TRUE' is not defined. Did you mean: 'True'?
int(FALSE)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    int(FALSE)
NameError: name 'FALSE' is not defined. Did you mean: 'False'?




#float
float(4)
4.0
float(8.6)
8.6
float(6+7j)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    float(6+7j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(TRUE)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    float(TRUE)
NameError: name 'TRUE' is not defined. Did you mean: 'True'?
float("True")
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    float("True")
ValueError: could not convert string to float: 'True'
>>> float(TRUE)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    float(TRUE)
NameError: name 'TRUE' is not defined. Did you mean: 'True'?
>>> 
>>> 
>>> 
>>> 
>>> 
>>> #str
>>> str(5)
'5'
>>> str(2.7)
'2.7'
>>> str("python")
'python'
>>> str(True)
'True'
>>> str(False)
'False'
>>> 
>>> 
>>> #complex
>>> complex(5)
(5+0j)
>>> complex(5.6)
(5.6+0j)
>>> complex("asad")
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    complex("asad")
ValueError: complex() arg is a malformed string
>>> complex(7+9j)
(7+9j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
