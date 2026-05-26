# Python - 用户输入

每个计算机应用程序都应该有一个在运行时接受用户输入的配置。这使得应用程序具有交互性。根据其开发方式，应用程序可以接受在控制台`sys.stdin`中输入的文本、图形布局或基于 Web 的界面形式的用户输入。在本章中，我们将学习Python如何接受来自控制台的用户输入，并在同一控制台上显示输出。

## Python 用户输入函数

Python为我们提供了两个内置函数来读取键盘输入。

*   `input()`函数
*   `raw_input()` 函数

Python 解释器以交互和脚本模式工作。虽然交互模式有利于快速评估，但效率较低。对于重复执行同一组指令，应使用脚本模式。

让我们首先编写一个简单的 Python 脚本。

```python
#! /usr/bin/python3.11

name = "Kiran"
city = "Hyderabad"

print ("Hello My name is", name)
print ("I am from", city)
```

将上面的代码保存为 `hello.py` 并从命令行运行它。这是输出

```
C:\python311> python hello.py
Hello My name is Kiran
I am from Hyderabad
```

该程序只是打印其中两个变量的值。如果重复运行该程序，每次都会显示相同的输出。要将程序用于其他名称和城市，您可以编辑代码，将名称更改为“Ravi”，将城市更改为“Chennai”。每次需要分配不同的值时，您都必须编辑程序，保存并运行，这不是理想的方式。

## input() 函数

显然，您需要某种机制在程序运行时为运行时的变量分配不同的值。Python 的`input()`函数执行相同的工作。

以下是 Python 标准库 `input()` 函数的语法。

```python
>>> var = input()
```

当解释器遇到 `input()` 函数时，它会等待用户从标准输入流（键盘）输入数据，直到按下 Enter 键。字符序列可以存储在字符串变量中以供进一步使用。

读取 Enter 键后，程序将继续执行下一条语句。让我们更改我们的程序，将用户输入存储在 `name` 和 `city` 变量中。

```python
#! /usr/bin/python3.11

name = input()
city = input()

print ("Hello My name is", name)
print ("I am from ", city)
```

当你运行时，你会发现光标正在等待用户的输入。输入名称和城市的值。使用输入的数据，将显示输出。

```
Ravi
Chennai
Hello My name is Ravi
I am from Chennai
```

现在，程序中的变量没有分配任何特定值。每次运行时，可以输入不同的值。这样，您的程序就变得真正具有交互性了。

在 `input()` 函数中，您可以给出`提示`文本，当您运行代码时，该提示文本将出现在光标之前。

```python
#! /usr/bin/python3.11

name = input("Enter your name : ")
city = input("Enter your city : ")

print ("Hello My name is", name)
print ("I am from ", city)
```

运行程序时会显示提示消息，基本上是帮助用户输入什么内容。

```
Enter your name: Praveen Rao
Enter your city: Bengaluru
Hello My name is Praveen Rao
I am from Bengaluru
```

## raw_input() 函数

`raw_input()`函数的工作方式与`input()`函数类似。这里唯一的一点是，这个函数在Python 2.7中可用，并且在Python 3.6中已重命名为`input()`

以下是`raw_input()`函数的语法：

```python
>>> var = raw_input ([prompt text])
```

让我们使用 `raw_input()` 函数重写上面的程序：

```python
#! /usr/bin/python3.11

name = raw_input("Eneter your name - ")
city = raw_input("Enter city name - ")

print ("Hello My name is", name)
print ("I am from ", city)
```

当你运行时，你会发现光标正在等待用户的输入。输入名称和城市的值。使用输入的数据，将显示输出。

```
Eneter your name - Ravi
Enter city name - Chennai
Hello My name is Ravi
I am from Chennai
```

## 接受数字输入

让我们编写一段 Python 代码，接受用户提供的矩形的宽度和高度并计算面积。

```python
#! /usr/bin/python3.11

width = input("Enter width : ")
height = input("Enter height : ")

area = width*height
print ("Area of rectangle = ", area)
```

运行程序，然后输入宽度和高度。

```
Enter width: 20
Enter height: 30
Traceback (most recent call last):
  File "C:\Python311\var1.py", line 5, in <module>
   area = width*height
TypeError: can't multiply sequence by non-int of type 'str'
```

为什么这里会出现`类型错误`？原因是，Python 总是将用户输入读取为字符串。因此，`width="20"` 和 `height="30"` 是字符串，显然你不能执行两个字符串的乘法。

为了解决这个问题，我们将使用`int()`，这是 Python 标准库中的另一个内置函数。它将字符串对象转换为整数。

要接受用户的整数输入，请读取字符串中的输入，然后使用 `int()` 函数将其转换为整数 -

```python
w = input("Enter width : ")
width = int(w)

h = input("Enter height : ")
height = int(h)
```

您可以将输入和类型转换语句合并为一个 -

```python
#! /usr/bin/python3.11

width = int(input("Enter width : "))
height = int(input("Enter height : "))

area = width*height
print ("Area of rectangle = ", area)
```

现在您可以向程序中的两个变量输入任何整数值 -

```
Enter width: 20
Enter height: 30
Area of rectangle = 600
```

Python 的`float()`函数将字符串转换为浮点对象。以下程序接受用户输入并将其解析为浮点变量 - 利率，并计算用户输入的金额的利息。

```python
#! /usr/bin/python3.11

amount = float(input("Enter Amount : "))
rate = float(input("Enter rate of interest : "))

interest = amount*rate/100
print ("Amount: ", amount, "Interest: ", interest)
```

程序要求用户输入金额和费率；并显示结果如下 -

```
Enter Amount: 12500
Enter rate of interest: 6.5
Amount: 12500.0 Interest: 812.5
```

### print() 函数

Python 的 `print()` 函数是一个内置函数。它是最常用的函数，在 Python 控制台或标准输出`sys.stdout`上显示括号中给出的 Python 表达式的值。

```python
print ("Hello World ")
```

括号内可以有任意数量的 Python 表达式。它们必须用逗号分隔。列表中的每个项目可以是任何 Python 对象或有效的 Python 表达式。

```python
#! /usr/bin/python3.11

a = "Hello World"
b = 100
c = 25.50
d = 5+6j
print ("Message: a)
print (b, c, b-c)
print(pow(100, 0.5), pow(c,2))
```

对 `print()` 的第一次调用显示字符串文字和字符串变量。第二个打印两个变量的值及其减法。`pow()`函数计算数字的平方根和变量的平方值。

```
Message Hello World
100 25.5 74.5
10.0 650.25
```

如果 `print()` 函数的括号中有多个逗号分隔的对象，则这些值之间用空格“”分隔。要使用任何其他字符作为分隔符，请为 `print()` 函数定义`sep参数。`该参数应位于要打印的表达式列表之后。

在 `print()` 函数的以下输出中，变量以逗号分隔。

```python
#! /usr/bin/python3.11

city="Hyderabad"
state="Telangana"
country="India"
print(city, state, country, sep=',')
```

`sep=','` 的效果可以在结果中看到 -

```
Hyderabad,Telangana,India
```

默认情况下，`print()` 函数在末尾发出一个换行符（'\n'）。结果，下一个 `print()` 语句的输出出现在控制台的下一行。

```python
city="Hyderabad"
state="Telangana"
print("City:", city)
print("State:", state)
```

输出显示两行 -

```
City: Hyderabad
State: Telangana
```

要使这两行出现在同一行，请在第一个 `print()` 函数中定义`end参数并将其设置为空白字符串“”。`

```python
city="Hyderabad"
state="Telangana"
country="India"

print("City:", city, end=" ")
print("State:", state)
```

两个 `print()` 函数的输出连续出现。

```
City: Hyderabad State: Telangana
```