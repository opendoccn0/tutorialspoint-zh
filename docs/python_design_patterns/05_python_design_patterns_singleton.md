# Python 设计模式 - 单例

* * *

此模式将类的实例化限制为一个对象。它是一种创建模式，仅涉及一个类来创建方法和指定对象。

它提供了对所创建实例的全局访问点。

![单例模式](img/c2d6b14a4df88b3359b466bddd094426.png)

## 如何实现单例类？

下面的程序演示了单例类的实现，它打印多次创建的实例。

```
class Singleton:
   __instance = None
   @staticmethod 
   def getInstance():
      """ Static access method. """
      if Singleton.__instance == None:
         Singleton()
      return Singleton.__instance
   def __init__(self):
      """ Virtually private constructor. """
      if Singleton.__instance != None:
         raise Exception("This class is a singleton!")
      else:
         Singleton.__instance = self
s = Singleton()
print s

s = Singleton.getInstance()
print s

s = Singleton.getInstance()
print s

```

### 输出

上述程序生成以下输出 -

![单例的实现](img/c93e6ab62724a68238e608460698c1a0.png)

创建的实例数量相同，并且输出中列出的对象没有差异。