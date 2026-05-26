# Python - 构造函数

在面向对象编程中，类的对象由一个或多个实例变量或属性来表征，其值对于每个对象都是唯一的。例如，如果 `Employee` 类有一个实例属性作为名称。它的每个对象 `e1` 和 `e2` 的 `name` 变量可能具有不同的值。

构造函数是类中的实例方法，每当声明该类的新对象时都会自动调用该方法。构造函数的作用是在声明对象后立即为实例变量赋值。

Python 使用一种名为 `__init__()` 的特殊方法在声明对象后立即初始化该对象的实例变量。

`__init__()` 方法充当构造函数。它需要一个强制参数 `self`，即对对象的引用。

```
def __init__(self):
    #initialize instance variables
```

`__init__()` 方法以及类中的任何实例方法都有一个强制参数 `self`。但是，您可以为第一个参数指定任何名称，不一定是 `self`。

让我们在 `Employee` 类中定义构造函数来将 `name` 和 `age` 初始化为实例变量。然后我们可以访问其对象的这些属性。

### 例子

```
class Employee:
   'Common base class for all employees'
   def __init__(self):
      self.name = "Bhavana"
      self.age = 24

e1 = Employee()
print ("Name: {}".format(e1.name))
print ("age: {}".format(e1.age))
```

它将产生以下 `输出`-

```
Name: Bhavana
age: 24
```

## 参数化构造函数

对于上面的 `Employee` 类，我们声明的每个对象的实例变量 `name` 和 `age` 都将具有相同的值。要声明具有不同属性而不是默认属性的对象，请为 `__init__()` 方法定义参数。（方法只不过是在类中定义的函数。）

### 例子

在此示例中，`__init__()` 构造函数有两个形式参数。我们声明具有不同值的 `Employee` 对象 -

```
class Employee:
   'Common base class for all employees'
   def __init__(self, name, age):
      self.name = name
      self.age = age

e1 = Employee("Bhavana", 24)
e2 = Employee("Bharat", 25)

print ("Name: {}".format(e1.name))
print ("age: {}".format(e1.age))
print ("Name: {}".format(e2.name))
print ("age: {}".format(e2.age))
```

它将产生以下 `输出`-

```
Name: Bhavana
age: 24
Name: Bharat
age: 25
```

您可以将默认值分配给构造函数中的形式参数，以便可以在传递或不传递参数的情况下实例化对象。

```
class Employee:
   'Common base class for all employees'
   def __init__(self, name="Bhavana", age=24):
      self.name = name
      self.age = age

e1 = Employee()
e2 = Employee("Bharat", 25)

print ("Name: {}".format(e1.name))
print ("age: {}".format(e1.age))
print ("Name: {}".format(e2.name))
print ("age: {}".format(e2.age))
```

它将产生以下 `输出`-

```
Name: Bhavana
age: 24
Name: Bharat
age: 25
```

## Python - 实例方法

除了 `__init__()` 构造函数之外，类中还可以定义一个或多个实例方法。以 `self` 作为形式参数之一的方法称为实例方法，因为它由特定对象调用。

### 例子

在以下示例中定义了 `displayEmployee()` 方法。它返回调用该方法的 `Employee` 对象的姓名和年龄属性。

```
class Employee:
   def __init__(self, name="Bhavana", age=24):
      self.name = name
      self.age = age
   def displayEmployee(self):
      print ("Name : ", self.name, ", age: ", self.age)

e1 = Employee()
e2 = Employee("Bharat", 25)

e1.displayEmployee()
e2.displayEmployee()
```

它将产生以下 `输出`-

```
Name : Bhavana , age: 24
Name : Bharat , age: 25
```

您可以随时添加、删除或修改类和对象的属性 -

```
emp1.salary = 7000 # Add a 'salary' attribute.
emp1.name = 'xyz' # Modify 'name' attribute.
del emp1.salary # Delete 'salary' attribute.
```

您可以使用以下函数，而不是使用普通语句来访问属性 -

*   `getattr(obj, name[, default])` - 访问对象的属性。
*   `hasattr(obj,name)` - 检查属性是否存在。
*   `setattr(obj,name,value)` - 设置属性。如果属性不存在，则会创建它。
*   `delattr(obj, name)` - 删除属性。

```
print (hasattr(e1, 'salary')) # Returns true if 'salary' attribute exists
print (getattr(e1, 'name')) # Returns value of 'name' attribute
setattr(e1, 'salary', 7000) # Set attribute 'salary' at 8
delattr(e1, 'age') # Delete attribute 'age'
```

它将产生以下 `输出`-

```
False
Bhavana
```