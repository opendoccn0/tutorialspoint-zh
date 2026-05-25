# MATLAB - 数据输出

* * *

MATLAB 中的数据导出（或输出）意味着写入文件。MATLAB 允许您在另一个读取 ASCII 文件的应用程序中使用您的数据。为此，MATLAB 提供了多种数据导出选项。

您可以创建以下类型的文件 -

*   来自数组的矩形分隔 ASCII 数据文件。

*   击键日记（或日志）文件和结果文本输出。

*   使用 fprintf 等低级函数的专用 ASCII 文件。

*   MEX 文件，用于访问写入特定文本文件格式的 C/C++ 或 Fortran 例程。

除此之外，您还可以将数据导出到电子表格。

有两种方法可以将数值数组导出为分隔的 ASCII 数据文件 -

*   使用**save**函数并指定**-ascii**限定符

*   使用**dlmwrite**函数

使用保存功能的语法是 -

```
save my_data.out num_array -ascii

```

其中，*my_data.out*是创建的分隔 ASCII 数据文件，*num_array*是数值数组， **-ascii**是说明符。

使用**dlmwrite**函数的语法是 -

```
dlmwrite('my_data.out', num_array, 'dlm_char')

```

其中，*my_data.out*是创建的分隔 ASCII 数据文件，*num_array*是数值数组， *dlm_char*是分隔符。

## 例子

下面的例子演示了这个概念。创建一个脚本文件并输入以下代码 -

[*现场演示*](http://tpcg.io/kv3bPU) *```
num_array = [ 1 2 3 4 ; 4 5 6 7; 7 8 9 0];
save array_data1.out num_array -ascii;
type array_data1.out
dlmwrite('array_data2.out', num_array, ' ');
type array_data2.out

```

当您运行该文件时，它会显示以下结果 -

```
   1.0000000e+00   2.0000000e+00   3.0000000e+00   4.0000000e+00
   4.0000000e+00   5.0000000e+00   6.0000000e+00   7.0000000e+00
   7.0000000e+00   8.0000000e+00   9.0000000e+00   0.0000000e+00

1 2 3 4
4 5 6 7
7 8 9 0

```

请注意，save -ascii 命令和 dlmwrite 函数不适用于元胞数组作为输入。要从元胞数组的内容创建分隔的 ASCII 文件，您可以

*   **或者，使用cell2mat**函数将元胞数组转换为矩阵

*   或者使用低级文件 I/O 函数导出元胞数组。

如果使用**save**函数将字符数组写入 ASCII 文件，它会将字符的 ASCII 等效项写入该文件。

例如，让我们将单词“hello”写入文件 -

[*现场演示*](http://tpcg.io/9IBzFL) *```
h = 'hello';
save textdata.out h -ascii
type textdata.out

```

MATLAB 执行上述语句并显示以下结果。这是 8 位 ASCII 格式的字符串“hello”的字符。

```
1.0400000e+02   1.0100000e+02   1.0800000e+02   1.0800000e+02   1.1100000e+02

```

## 写入日记文件

日记文件是 MATLAB 会话的活动日志。日记功能在磁盘文件中创建会话的精确副本，不包括图形。

要打开日记功能，请输入 -

```
diary

```

或者，您可以给出日志文件的名称，例如 -

```
diary logdata.out

```

关闭日记功能 -

```
diary off

```

您可以在文本编辑器中打开日记文件。

## 使用低级 I/O 将数据导出到文本数据文件

到目前为止，我们已经导出了数值数组。但是，您可能需要创建其他文本文件，包括数字和字符数据的组合、非矩形输出文件或具有非 ASCII 编码方案的文件。为此，MATLAB 提供了低级**fprintf**函数。

与低级 I/O 文件活动一样，在导出之前，您需要使用**fopen**函数打开或创建文件并获取文件标识符。默认情况下，fopen 打开一个文件以进行只读访问。您应该指定写入或附加的权限，例如“w”或“a”。

处理完文件后，需要使用**fclose(fid)**函数关闭它。

下面的例子演示了这个概念 -

### 例子

创建一个脚本文件并在其中键入以下代码 -

[*现场演示*](http://tpcg.io/hxRydz) *```
% create a matrix y, with two rows
x = 0:10:100;
y = [x; log(x)];

% open a file for writing
fid = fopen('logtable.txt', 'w');

% Table Header
fprintf(fid, 'Log     Function\n\n');

% print values in column order
% two values appear on each row of the file
fprintf(fid, '%f    %f\n', y);
fclose(fid);

% display the file created
type logtable.txt

```

当您运行该文件时，它会显示以下结果 -

```
Log         Function

0.000000    -Inf
10.000000    2.302585
20.000000    2.995732
30.000000    3.401197
40.000000    3.688879
50.000000    3.912023
60.000000    4.094345
70.000000    4.248495
80.000000    4.382027
90.000000    4.499810
100.000000    4.605170

```***