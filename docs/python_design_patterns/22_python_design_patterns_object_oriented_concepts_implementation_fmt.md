# 面向对象的概念实现

在本章中，我们将重点讨论使用面向对象概念的模式及其在 Python 中的实现。当我们围绕语句块设计程序并围绕函数操作数据时，这称为面向过程的编程。在面向对象编程中，有两个主要实例，称为类和对象。

## 如何实现类和对象变量？

类和对象变量的实现如下 -

```python
class Robot:
   population = 0

   def __init__(self, name):
      self.name = name
      print("(Initializing {})".format(self.name))
      Robot.population += 1

   def die(self):
      print("{} is being destroyed!".format(self.name))
      Robot.population -= 1
      if Robot.population == 0:
         print("{} was the last one.".format(self.name))
      else:
         print("There are still {:d} robots working.".format(
            Robot.population))

   def say_hi(self):
      print("Greetings, my masters call me {}.".format(self.name))

   @classmethod
   def how_many(cls):
      print("We have {:d} robots.".format(cls.population))

droid1 = Robot("R2-D2")
droid1.say_hi()
Robot.how_many()

droid2 = Robot("C-3PO")
droid2.say_hi()
Robot.how_many()

print("\nRobots can do some work here.\n")

print("Robots have finished their work. So let's destroy them.")
droid1.die()
droid2.die()

Robot.how_many()
```

### 输出

上述程序生成以下输出 -

![面向对象的概念实现](img/4fd3be82af1679af0d0192d4782fe44f.png)

### 解释

此图有助于演示类和对象变量的本质。

*   `population` 属于 `Robot` 类别。因此，它被称为类变量或对象。
*   在这里，我们将总体类变量称为 `Robot.population`，而不是 `self.population`。