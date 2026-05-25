# MATLAB - 变量

* * *

在 MATLAB 环境中，每个变量都是数组或矩阵。

您可以通过简单的方式分配变量。例如，

[*现场演示*](http://tpcg.io/OLrRT3) *```
x = 3	       % defining x and initializing it with a value

```

MATLAB 将执行上述语句并返回以下结果 -

```
x = 3

```

*它创建一个名为x*的 1×1 矩阵，并将值 3 存储在其元素中。让我们看另一个例子，

[*现场演示*](http://tpcg.io/jJqTDq) *```
x = sqrt(16) 	% defining x and initializing it with an expression

```

MATLAB 将执行上述语句并返回以下结果 -

```
x = 4

```

请注意 -

*   将变量输入系统后，您可以稍后引用它。

*   变量在使用之前必须有值。

*   当表达式返回未分配给任何变量的结果时，系统会将其分配给名为 ans 的变量，以便稍后使用。

例如，

[*现场演示*](http://tpcg.io/Et2gMW) *```
sqrt(78)

```

MATLAB 将执行上述语句并返回以下结果 -

```
ans =  8.8318

```

您可以使用此变量**ans** -

[*现场演示*](http://tpcg.io/V6a4q8) *```
sqrt(78);
9876/ans

```

MATLAB 将执行上述语句并返回以下结果 -

```
ans =  1118.2

```

让我们看另一个例子 -

[*现场演示*](http://tpcg.io/uYnzix) *```
x = 7 * 8;
y = x * 7.89

```

MATLAB 将执行上述语句并返回以下结果 -

```
y =  441.84

```

## 多项作业

您可以在同一行上进行多个作业。例如，

[*现场演示*](http://tpcg.io/iTtAtL) *```
a = 2; b = 7; c = a * b

```

MATLAB 将执行上述语句并返回以下结果 -

```
c = 14

```

## 我忘记了变量！

who命令显示您使用**过**的所有变量名称。

```
who

```

MATLAB 将执行上述语句并返回以下结果 -

```
Your variables are:
a    ans  b    c   

```

whos命令显示有关变量的更多信息**-**

*   当前内存中的变量
*   每个变量的类型
*   分配给每个变量的内存
*   它们是否是复杂变量

```
whos

```

MATLAB 将执行上述语句并返回以下结果 -

```
Attr Name        Size        Bytes      Class
==== ====        ====        ====       ===== 
   a             1x1           8        double
   ans           1x70         757        cell
   b             1x1           8        double
   c             1x1           8        double

Total is 73 elements using 781 bytes     

```

**清除**命令从内存中删除所有（或指定的）变量。

```
clear x     % it will delete x, won't display anything
clear       % it will delete all variables in the workspace
            %  peacefully and unobtrusively 

```

## 长作业

长赋值可以通过使用省略号 (...) 扩展到另一行。例如，

[*现场演示*](http://tpcg.io/B3mfnW) *```
initial_velocity = 0;
acceleration = 9.8;
time = 20;
final_velocity = initial_velocity + acceleration * time

```

MATLAB 将执行上述语句并返回以下结果 -

```
final_velocity = 196

```

## 格式命令

默认情况下，MATLAB 显示具有四位小数值的数字。这称为**短格式**。

但是，如果您想要更高的精度，则需要使用**format**命令。

format **long**命令显示小数点后 16 位。

例如 -

[*现场演示*](http://tpcg.io/zd1GYC) *```
format long
x = 7 + 10/3 + 5 ^ 1.2

```

MATLAB 将执行上述语句并返回以下结果 -

```
x = 17.2319816406394

```

另一个例子，

[*现场演示*](http://tpcg.io/klmkjd) *```
format short
x = 7 + 10/3 + 5 ^ 1.2

```

MATLAB 将执行上述语句并返回以下结果 -

```
x = 17.232

```

formatbank命令**将**数字四舍五入到小数点后两位。例如，

[*现场演示*](http://tpcg.io/O8OsU0) *```
format bank
daily_wage = 177.45;
weekly_wage = daily_wage * 6

```

MATLAB 将执行上述语句并返回以下结果 -

```
weekly_wage = 1064.70

```

MATLAB 使用指数表示法显示大数。

format **Short e**命令允许以指数形式显示，具有四位小数加指数。

例如，

[*现场演示*](http://tpcg.io/NhHIuP) *```
format short e
4.678 * 4.9

```

MATLAB 将执行上述语句并返回以下结果 -

```
ans = 2.2922e+01

```

format **long e**命令允许以指数形式显示，具有四位小数加指数。例如，

[*现场演示*](http://tpcg.io/VqPGSW) *```
format long e
x = pi

```

MATLAB 将执行上述语句并返回以下结果 -

```
x = 3.141592653589793e+00

```

格式**rat**命令给出了计算结果最接近的有理表达式。例如，

[*现场演示*](http://tpcg.io/UDTGXT) *```
format rat
4.678 * 4.9

```

MATLAB 将执行上述语句并返回以下结果 -

```
ans = 34177/1491 

```

## 创建向量

向量是一维数字数组。MATLAB 允许创建两种类型的向量 -

*   行向量
*   列向量

**行向量**是通过将元素集括在方括号中并使用空格或逗号分隔元素来创建的。

例如，

[*现场演示*](http://tpcg.io/LmINmJ) *```
r = [7 8 9 10 11]

```

MATLAB 将执行上述语句并返回以下结果 -

```
r =

   7    8    9   10   11 

```

另一个例子，

[*现场演示*](http://tpcg.io/jOFUwn) *```
r = [7 8 9 10 11];
t = [2, 3, 4, 5, 6];
res = r + t

```

MATLAB 将执行上述语句并返回以下结果 -

```
res =

         9         11         13         15         17

```

**列向量**是通过将元素集括在方括号中并使用分号 (;) 来分隔元素来创建的。

[*现场演示*](http://tpcg.io/KypbfL) *```
c = [7;  8;  9;  10; 11]

```

MATLAB 将执行上述语句并返回以下结果 -

```
c =
       7       
       8       
       9       
      10       
      11  

```

## 创建矩阵

矩阵是二维数字数组。

在 MATLAB 中，通过将每一行输入为空格或逗号分隔元素的序列来创建矩阵，行尾以分号分隔。例如，让我们创建一个 3×3 矩阵：

[*现场演示*](http://tpcg.io/qEEGC1) *```
m = [1 2 3; 4 5 6; 7 8 9]

```

MATLAB 将执行上述语句并返回以下结果 -

```
m =
       1              2              3       
       4              5              6       
       7              8              9       

```*****************