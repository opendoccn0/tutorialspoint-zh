# java.lang.reflect - 异常

## 介绍

`java.lang.reflect` **Exceptions**包含反射操作期间可能发生的异常。

## 例外情况总结

| 先生。 | 异常情况及说明 |
| :--- | :--- |
| 1 | **调用目标异常**`InvocationTargetException`是一个检查异常，它包装由调用的方法或构造函数引发的异常。 |
| 2 | **格式错误的参数化类型异常**当需要实例化的反射方法遇到语义错误的参数化类型时抛出。 |
| 3 | **未声明的ThrowableException**如果代理实例的调用处理程序的`invoke`方法抛出一个已检查异常（不可分配给`RuntimeException`或`Error`的`Throwable`），且该异常不可分配给该方法的`throws`子句中声明的任何异常类型，则由代理实例上的方法调用引发。在代理实例上调用并分派到调用处理程序。 |