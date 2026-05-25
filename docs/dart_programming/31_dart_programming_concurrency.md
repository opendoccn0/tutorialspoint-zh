# Dart 编程 - 并发

* * *

**并发**是指同时执行多个指令序列。它涉及同时执行多项任务。

Dart 使用**Isolates**作为并行工作的工具。dart **:isolate** 包是 Dart 的解决方案，它采用单线程 Dart 代码并允许应用程序更好地利用可用的硬件。

**顾名思义，**隔离是运行代码的隔离单元。**在它们之间发送数据的唯一方法是传递消息，就像在客户端和服务器之间传递消息的方式一样。隔离有助于**程序**立即利用多核微处理器。**

 **## 例子

让我们举一个例子来更好地理解这个概念。

[*现场演示*](http://tpcg.io/2YMDWV) *```
import 'dart:isolate';  
void foo(var message){ 
   print('execution from foo ... the message is :${message}'); 
}  
void main(){ 
   Isolate.spawn(foo,'Hello!!'); 
   Isolate.spawn(foo,'Greetings!!'); 
   Isolate.spawn(foo,'Welcome!!'); 

   print('execution from main1'); 
   print('execution from main2'); 
   print('execution from main3'); 
}

```

在这里，**Isolate**类的**spawn**方法有助于与我们的代码的其余部分并行运行函数**foo 。****生成**函数有两个参数 -

 *******   要生成的函数，以及
*   将传递给生成函数的对象。

如果没有对象要传递给生成的函数，则可以向其传递 NULL 值。

这两个函数**（foo 和 main）**不一定每次都以相同的顺序运行。无法保证**foo**何时执行以及**main()**何时执行。每次运行的输出都会不同。

### 输出1

```
execution from main1 
execution from main2 
execution from main3 
execution from foo ... the message is :Hello!! 

```

### 输出2

```
execution from main1 
execution from main2 
execution from main3 
execution from foo ... the message is :Welcome!! 
execution from foo ... the message is :Hello!! 
execution from foo ... the message is :Greetings!! 

```

从输出中，我们可以得出结论，Dart 代码可以从正在运行的代码中生成新的**隔离**，就像 Java 或 C# 代码可以启动新线程一样。

**隔离**与线程的不同之处在于**隔离**有自己的内存。**隔离**之间无法共享变量——**隔离**之间通信的唯一方法是通过消息传递。

**注意**- 对于不同的硬件和操作系统配置，上述输出将有所不同。

### 孤立与未来

异步执行复杂的计算工作对于确保应用程序的响应能力非常重要。**Dart Future**是一种在异步任务完成后检索其值的机制，而**Dart Isolates**是一种抽象并行性并在实用的高级基础上实现它的工具。*********