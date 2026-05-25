# 试车手

* * *

## 什么是测试驱动程序？

在自下而上的集成测试期间使用测试驱动程序，以模拟尚未集成的上层模块的Behave。测试驱动程序是充当调用模块的临时替换的模块，并提供与实际产品相同的输出。

当软件需要与外部系统交互时也会使用驱动程序，并且通常比存根复杂。

## 驱动程序 - 流程图：

![驱动程序在自下而上集成测试中的作用](img/946dd1fde090c5b054f9287d2487e7c8.png)

上图清楚地表明模块 4、5、6 和 7 无法集成，而上述模块仍在开发中，目前无法集成。因此，驱动程序用于测试模块。集成的顺序为：

```
4,2
5,2
6,3
7,3
2,1
3,1

```

## 测试方法：

```
+ Firstly, the integration between the modules 4,5,6 and 7
+ Test the integration between the module 4 and 5 with Driver 2
+ Test the integration between the module 6 and 7 with Driver 3

```