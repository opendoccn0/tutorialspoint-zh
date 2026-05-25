# 浸泡测试

* * *

## 什么是浸泡测试？

浸泡测试也称为耐久性测试，用于确定被测应用程序是否可以承受连续负载。

浸泡测试是非功能测试，涉及检查系统是否能够在较长时间内承受巨大的负载，并通过测量系统的反应参数来检查。

## 发现的问题 - 浸泡测试：

*   严重的内存泄漏最终会导致应用程序或操作系统崩溃

*   未能关闭系统各层之间的连接可能会导致系统的部分或所有模块停止运行。

*   在某些情况下未能关闭数据库连接可能会导致系统完全崩溃。

*   由于长时间的测试导致应用程序效率降低，系统的响应时间逐渐缩短。

## 例子：

```
A system may behave as expected when tested for about 2 hours but when the same system is tested for 5 hours or even more than that, the problems such as memory leaks cause the system to fail or behave randomly or even the application might crash.
```