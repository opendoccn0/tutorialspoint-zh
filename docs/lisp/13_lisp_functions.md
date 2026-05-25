# LISP - 函数

* * *

函数是一组共同执行任务的语句。

您可以将代码划分为单独的函数。如何在不同的函数之间划分代码取决于您，但逻辑上的划分通常是让每个函数执行特定的任务。

## 在 LISP 中定义函数

**名为defun 的**宏用于定义函数。defun宏需要三个参数**-**

*   函数名称
*   函数参数
*   函数体

defun 的语法是 -

```
(defun name (parameter-list) "Optional documentation string." body)

```

让我们用简单的例子来说明这个概念。

### 实施例1

让我们编写一个名为*averagenum*的函数，它将打印四个数字的平均值。我们将把这些数字作为参数发送。

创建一个名为 main.lisp 的新源代码文件，并在其中键入以下代码。

[*现场演示*](http://tpcg.io/h23YdU) *```
(defun averagenum (n1 n2 n3 n4)
   (/ ( + n1 n2 n3 n4) 4)
)
(write(averagenum 10 20 30 40))

```

当您执行代码时，它会返回以下结果 -

```
25

```

### 实施例2

让我们定义并调用一个函数，当以圆的半径作为参数给出时，该函数将计算圆的面积。

创建一个名为 main.lisp 的新源代码文件，并在其中键入以下代码。

[*现场演示*](http://tpcg.io/iHu0yn) *```
(defun area-circle(rad)
   "Calculates area of a circle with given radius"
   (terpri)
   (format t "Radius: ~5f" rad)
   (format t "~%Area: ~10f" (* 3.141592 rad rad))
)
(area-circle 10)

```

当您执行代码时，它会返回以下结果 -

```
Radius:  10.0
Area:   314.1592

```

请注意 -

*   您可以提供一个空列表作为参数，这意味着该函数不带参数，列表为空，写为 ()。

*   LISP 还允许可选参数、多个参数和关键字参数。

*   文档字符串描述了该函数的用途。它与函数的名称相关联，可以使用**文档**函数获得。

*   函数体可以由任意数量的 Lisp 表达式组成。

*   主体中最后一个表达式的值作为函数的值返回。

*   **您还可以使用return-from**特殊运算符从函数返回值。

让我们简单讨论一下上述概念。单击以下链接查找详细信息 -

*   [可选参数](/lisp/lisp_optional_parameters.htm)

*   [其余参数](/lisp/lisp_rest_parameters.htm)

*   [关键字参数](/lisp/lisp_keyword_parameters.htm)

*   [从函数返回值](/lisp/lisp_returning_values_functions.htm)

*   [拉姆达函数](/lisp/lisp_lambda_functions.htm)

*   [映射函数](/lisp/lisp_mapping_functions.htm)**