# Python - 匿名类和对象

Python 的内置 `type()` 函数返回对象所属的类。在Python中，类，无论是内置类还是用户定义类都是 `class` 类型的对象。

## 例子

```python
class myclass:
   def __init__(self):
      self.myvar=10
      return

obj = myclass()

print ('class of int', type(int))
print ('class of list', type(list))
print ('class of dict', type(dict))
print ('class of myclass', type(myclass))
print ('class of obj', type(obj))
```

它将产生以下`输出`-

```python
class of int <class 'type'>
class of list <class 'type'>
class of dict <class 'type'>
class of myclass <class 'type'>
```

`type()` 有一个三参数版本，如下 -

## 句法

```python
newclass=type(name, bases, dict)
```

使用上面的语法，可以动态创建一个类。函数 `type()` 的三个参数是 -

*   `name` - 类的名称，成为新类的 `__name__` 属性
*   `bases` - 由父类组成的元组。如果不是派生类可以为空
*   `dict` - 字典形成包含属性和方法及其值的新类的名称空间。

我们可以使用上述版本的 `type()` 函数创建一个匿名类。`name` 参数是一个空字符串，第二个参数是一个类对象类的元组（请注意，Python 中的每个类都是从 `object` 类继承的）。我们添加某些实例变量作为第三个参数字典。我们暂时将其保留为空。

```python
anon=type('', (object, ), {})
```

创建这个匿名类的对象 -

```python
obj = anon()
print ("type of obj:", type(obj))
```

结果显示该对象是匿名类

```python
type of obj: <class '__main__.'>
```

## 例子

我们还可以动态添加实例变量和实例方法。看看这个例子 -

```python
def getA(self):
   return self.a
obj = type('',(object,),{'a':5,'b':6,'c':7,'getA':getA,'getB':lambda self : self.b})()
print (obj.getA(), obj.getB())
```

它将产生以下`输出`-

```python
5 6
```