# Python 设计模式 - 策略

* * *

策略模式是Behave模式的一种。策略模式的主要目标是使客户端能够选择不同的算法或过程来完成指定的任务。可以换入和换出不同的算法，而不会为上述任务带来任何复杂性。

此模式可用于提高访问外部资源时的灵活性。

## 战略模式如何实施？

下面显示的程序有助于实施策略模式。

```
import types

class StrategyExample:
   def __init__(self, func = None):
      self.name = 'Strategy Example 0'
      if func is not None:
         self.execute = types.MethodType(func, self)

   def execute(self):
      print(self.name)

def execute_replacement1(self): 
   print(self.name + 'from execute 1')

def execute_replacement2(self):
   print(self.name + 'from execute 2')

if __name__ == '__main__':
   strat0 = StrategyExample()
   strat1 = StrategyExample(execute_replacement1)
   strat1.name = 'Strategy Example 1'
   strat2 = StrategyExample(execute_replacement2)
   strat2.name = 'Strategy Example 2'
   strat0.execute()
   strat1.execute()
   strat2.execute()

```

### 输出

上述程序生成以下输出 -

![策略模式](img/6d42f241d86717c0b49d3758e875005d.png)

### 解释

它提供了执行输出的函数的策略列表。这种Behave模式的主要焦点是Behave。