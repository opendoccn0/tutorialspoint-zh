# Erlang - 数字

在 Erlang 中，有两种类型的数字文字：整数和浮点数。以下是一些示例，展示了如何在 Erlang 中使用整数和浮点数。

## 整数

以下程序显示了如何将数字数据类型用作整数的示例。该程序显示 2 个整数的加法。

### 例子

[*现场演示*](http://tpcg.io/vDp1w8)

```
-module(helloworld). 
-export([start/0]). 

start() -> 
   io:fwrite("~w",[1+1]).
```

上述程序的输出如下 -

### 输出

```
2
```

## Float

以下程序显示了如何将数字数据类型用作浮点的示例。该程序显示 2 个整数的加法。

### 例子

[*现场演示*](http://tpcg.io/LjywQA)

```
-module(helloworld).
-export([start/0]). 

start() -> 
   io:fwrite("~w",[1.1+1.2]).
```

上述程序的输出如下 -

### 输出

```
2.3
```

## 显示浮点数和指数

当使用`fwrite`方法将值输出到控制台时，可以使用格式化参数来将数字输出为浮点数或指数数。让我们看看如何实现这一目标。

### 例子

[*现场演示*](http://tpcg.io/5vOkbd)

```
-module(helloworld). 
-export([start/0]). 

start() -> 
   io:fwrite("~f~n",[1.1+1.2]), 
   io:fwrite("~e~n",[1.1+1.2]).
```

上述程序的输出如下 -

### 输出

```
2.300000
2.30000e+0
```

关于上述程序需要注意以下关键事项 -

*   当指定 `~f` 选项时，意味着参数是一个浮点数，写作`[-]ddd.ddd`，其中精度是小数点后的位数。默认精度为 6。
*   当指定 `~e` 选项时，意味着参数是一个浮点数，写为`[-]d.ddde+-ddd`，其中精度是写入的位数。默认精度为 6。

## 数字的数学函数

Erlang 中可以使用以下数学函数来表示数字。请注意，Erlang 的所有数学函数都存在于数学库中。因此，以下所有示例都将使用 import 语句导入数学库中的所有方法。

| 序号 | 数学函数及描述 |
| :--- | :--- |
| 1 | [`sin`](/erlang/erlang_sin.htm) 此方法返回指定值的正弦值。 |
| 2 | [`cos`](/erlang/erlang_cos.htm) 此方法返回指定值的余弦值。 |
| 3 | [`tan`](/erlang/erlang_tan.htm) 此方法返回指定值的正切值。 |
| 4 | [`asin`](/erlang/erlang_asin.htm) 该方法返回指定值的反正弦。 |
| 5 | [`acos`](/erlang/erlang_acos.htm) 该方法返回指定值的反余弦。 |
| 6 | [`atan`](/erlang/erlang_atan.htm) 该方法返回指定值的反正切值。 |
| 7 | [`exp`](/erlang/erlang_exp.htm) 该方法返回指定值的指数。 |
| 8 | [`log`](/erlang/erlang_log.htm) 该方法返回指定值的对数。 |
| 9 | [`abs`](/erlang/erlang_abs.htm) 该方法返回指定数字的绝对值。 |
| 10 | [`float`](/erlang/erlang_float.htm) 该方法将数字转换为浮点值。 |
| 11 | [`is_float`](/erlang/erlang_is_float.htm) 该方法检查数字是否为浮点值。 |
| 12 | [`is_integer`](/erlang/erlang_is_integer.htm) 该方法检查数字是否为整数值。 |