# MATLAB - 向量

* * *

向量是一维数字数组。MATLAB 允许创建两种类型的向量 -

*   行向量
*   列向量

## 行向量

**行向量**是通过将元素集括在方括号中并使用空格或逗号分隔元素来创建的。

[*现场演示*](http://tpcg.io/LmINmJ) *```
r = [7 8 9 10 11]

```

MATLAB 将执行上述语句并返回以下结果 -

```
r =

   7    8    9   10   11 

```

## 列向量

**列向量**是通过将元素集括在方括号中并使用分号分隔元素来创建的。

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

## 引用向量的元素

您可以通过多种方式引用向量的一个或多个元素。向量 v 的第 i^个分量称为 v(i)。例如 -

[*现场演示*](http://tpcg.io/9o0sjC) *```
v = [ 1; 2; 3; 4; 5; 6];	% creating a column vector of 6 elements
v(3)

```

MATLAB 将执行上述语句并返回以下结果 -

```
ans =  3

```

当您用冒号引用向量时，例如 v(:)，会列出该向量的所有组成部分。

[*现场演示*](http://tpcg.io/DOEIeM) *```
v = [ 1; 2; 3; 4; 5; 6];	% creating a column vector of 6 elements
v(:)

```

MATLAB 将执行上述语句并返回以下结果 -

```
ans =
     1
     2
     3
     4
     5
     6

```

MATLAB 允许您从向量中选择一系列元素。

例如，让我们创建一个包含 9 个元素的行向量*rv ，然后我们将通过编写****rv(3:7)***引用元素 3 到 7并创建一个名为*sub_rv*的新向量。

[*现场演示*](http://tpcg.io/JGNvrB) *```
rv = [1 2 3 4 5 6 7 8 9];
sub_rv = rv(3:7)

```

MATLAB 将执行上述语句并返回以下结果 -

```
sub_rv =

   3   4   5   6   7

```

## 向量运算

在本节中，让我们讨论以下向量运算 -

*   [向量的加法和减法](/matlab/matlab_vector_add_subtract.htm "向量的加法和减法")

*   [向量的标量乘法](/matlab/matlab_vector_scalar_multiplication.htm "向量的标量乘法")

*   [向量转置](/matlab/matlab_vector_transpose.htm "向量转置")

*   [追加向量](/matlab/matlab_vector_appending.htm "追加向量")

*   [向量的大小](/matlab/matlab_vector_magnitude.htm "向量的大小")

*   [矢量点积](/matlab/matlab_vector_dot_product.htm "矢量点积")

*   [具有均匀间隔元素的向量](/matlab/matlab_vector_uniformly_spaced.htm "具有均匀间隔元素的向量")*****