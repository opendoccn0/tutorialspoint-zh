# Python 设计模式 - 命令

* * *

命令模式在操作之间添加了一个抽象级别，并包含一个调用这些操作的对象。

在此设计模式中，客户端创建一个命令对象，其中包含要执行的命令列表。创建的命令对象实现特定的接口。

以下是命令模式的基本架构 -

![命令模式的架构](img/b82c9b2b62d31e887e847201589db729.png)

## 如何实现命令模式？

我们现在将了解如何实现设计模式。

```
def demo(a,b,c):
   print 'a:',a
   print 'b:',b
   print 'c:',c

class Command:
   def __init__(self, cmd, *args):
      self._cmd=cmd
      self._args=args

   def __call__(self, *args):
      return apply(self._cmd, self._args+args)
cmd = Command(dir,__builtins__)
print cmd()

cmd = Command(demo,1,2)
cmd(3)

```

### 输出

上述程序生成以下输出 -

![命令模式](img/fcbddfae1ac7cb17f4c00118d849158d.png)

### 解释

输出实现了Python语言中列出的所有命令和关键字。它打印变量的必要值。