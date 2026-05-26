# Python - 大小写匹配语句

在 3.10 版本之前，Python 缺乏类似于 C 或 C++ 中 `switch-case` 的功能。在 Python 3.10 中，引入了一种称为 `match-case` 的模式匹配技术，它类似于 C/C++/Java 等中可用的 `switch-case` 结构。

`match` 语句采用一个表达式，并将其值与作为一个或多个 `case` 块给出的连续模式进行比较。其用法更类似于 Rust 或 Haskell 等语言中的模式匹配，而不是 C 或 C++ 中的 `switch` 语句。仅执行第一个匹配的模式。还可以将值中的组件（序列元素或对象属性）提取到变量中。

## 句法

`match-case` 的基本用法是将变量与一个或多个值进行比较。

```
match variable_name:
   case 'pattern 1' : statement 1
   case 'pattern 2' : statement 2
   ...
   case 'pattern n' : statement n
```

## 例子

以下代码有一个名为 `weekday()` 的函数。它接收一个整数参数，将其与所有可能的工作日数值进行匹配，并返回相应的日期名称。

```
def weekday(n):
   match n:
      case 0: return "Monday"
      case 1: return "Tuesday"
      case 2: return "Wednesday"
      case 3: return "Thursday"
      case 4: return "Friday"
      case 5: return "Saturday"
      case 6: return "Sunday"
      case _: return "Invalid day number"
print (weekday(3))
print (weekday(6))
print (weekday(7))
```

## 输出

执行时，此代码将产生以下输出 -

```
Thursday
Sunday
Invalid day number
```

函数中的最后一个 `case` 语句将 `"_"` 作为要比较的值。它作为通配符情况，如果所有其他情况都不为真，则将被执行。

### 合并案例

有时，可能存在这样的情况：对于多个案例，必须采取类似的行动。为此，您可以使用 `"|"` 表示的 OR 运算符来组合案例。

### 例子

```
def access(user):
   match user:
      case "admin" | "manager": return "Full access"
      case "Guest": return "Limited access"
      case _: return "No access"
print (access("manager"))
print (access("Guest"))
print (access("Ravi"))
```

### 输出

上面的代码定义了一个名为 `access()` 的函数，并有一个字符串参数，代表用户的名称。对于 `admin` 或 `manager` 用户，系统授予完全访问权限；对于访客，访问受到限制；其余的则无法访问。

```
Full access
Limited access
No access
```

### 列表作为参数

由于 Python 可以将表达式与任何文字进行匹配，因此您可以使用列表作为 `case` 值。此外，对于列表中的可变数量的项目，可以使用 `"*"` 运算符将它们解析为序列。

### 例子

```
def greeting(details):
   match details:
      case [time, name]:
         return f'Good {time} {name}!'
      case [time, *names]:
         msg=''
         for name in names:
            msg+=f'Good {time} {name}!\n'
         return msg

print (greeting(["Morning", "Ravi"]))
print (greeting(["Afternoon","Guest"]))
print (greeting(["Evening", "Kajal", "Praveen", "Lata"]))
```

### 输出

执行时，此代码将产生以下输出 -

```
Good Morning Ravi!
Good Afternoon Guest!
Good Evening Kajal!
Good Evening Praveen!
Good Evening Lata!
```

## 在“Case”子句中使用“if”

通常，Python 将表达式与文字大小写进行匹配。但是，它允许您在 `case` 子句中包含 `if` 语句，以进行匹配变量的条件计算。

在以下示例中，函数参数是金额和持续时间的列表，并且要计算金额小于或大于 10000 的利息。条件包含在 `case` 子句中。

### 例子

```
def intr(details):
   match details:
      case [amt, duration] if amt<10000:
         return amt*10*duration/100
      case [amt, duration] if amt>=10000:
         return amt*15*duration/100
print ("Interest = ", intr([5000,5]))
print ("Interest = ", intr([15000,3]))
```

### 输出

执行时，此代码将产生以下输出 -

```
Interest = 2500.0
Interest = 6750.0
```