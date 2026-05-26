# MATLAB - 数据类型

MATLAB 不需要任何类型声明或维度声明。每当 MATLAB 遇到新的变量名时，它都会创建该变量并分配适当的内存空间。

如果变量已存在，则 MATLAB 会用新内容替换原始内容，并在必要时分配新的存储空间。

例如，

```
Total = 42
```

上面的语句创建一个名为`Total`的 1×1 矩阵，并在其中存储值 42。

## MATLAB 中可用的数据类型

MATLAB 提供 15 种基本数据类型。每种数据类型都以矩阵或数组的形式存储数据。该矩阵或数组的大小最小为 0×0，并且可以增长到任何大小的矩阵或数组。

下表显示了 MATLAB 中最常用的数据类型 -

| No. | 数据类型和描述 |
| --- | --- |
| 1 | `int8` 8 位有符号整数 |
| 2 | `uint8` 8 位无符号整数 |
| 3 | `int16` 16 位有符号整数 |
| 4 | `uint16` 16 位无符号整数 |
| 5 | `int32` 32 位有符号整数 |
| 6 | `uint32` 32 位无符号整数 |
| 7 | `int64` 64 位有符号整数 |
| 8 | `uint64` 64 位无符号整数 |
| 9 | `single` 单精度数值数据 |
| 10 | `double` 双精度数值数据 |
| 11 | `logical` 逻辑值 1 或 0，分别代表 `true` 和 `false` |
| 12 | `char` 字符数据（字符串存储为字符向量） |
| 13 | `cell` 索引单元数组，每个索引单元能够存储不同维度和数据类型的数组 |
| 14 | `struct` 类似 C 的结构，每个结构都具有能够存储不同维度和数据类型的数组的命名字段 |
| 15 | `function_handle` 指向函数的指针 |
| 16 | 用户类别 从用户定义的类构造的对象 |
| 17 | `java` 类 从 Java 类构造的对象 |

### 例子

使用以下代码创建脚本文件 -

[现场演示](http://tpcg.io/mL79yz)

```
str = 'Hello World!'
n = 2345
d = double(n)
un = uint32(789.50)
rn = 5678.92347
c = int32(rn)
```

当上面的代码被编译并执行时，它会产生以下结果 -

```
str = Hello World!
n =  2345
d =  2345
un = 790
rn = 5678.9
c =  5679
```

## 数据类型转换

MATLAB 提供了各种将值从一种数据类型转换为另一种数据类型的函数。下表显示了数据类型转换函数 -

| 函数 | 目的 |
| --- | --- |
| `char` | 转换为字符数组（字符串） |
| `int2str` | 将整数数据转换为字符串 |
| `mat2str` | 将矩阵转换为字符串 |
| `num2str` | 将数字转换为字符串 |
| `str2double` | 将字符串转换为双精度值 |
| `str2num` | 将字符串转换为数字 |
| `native2unicode` | 将数字字节转换为 Unicode 字符 |
| `unicode2native` | 将 Unicode 字符转换为数字字节 |
| `base2dec` | 将 N 基数字符串转换为十进制数 |
| `bin2dec` | 将二进制数字字符串转换为十进制数字 |
| `dec2base` | 将字符串中的小数转换为以 N 为基数的数字 |
| `dec2bin` | 将字符串中的十进制数转换为二进制数 |
| `dec2hex` | 将字符串中的十进制数转换为十六进制数 |
| `hex2dec` | 将十六进制数字字符串转换为十进制数字 |
| `hex2num` | 将十六进制数字字符串转换为双精度数字 |
| `num2hex` | 将单打和双打转换为 IEEE 十六进制字符串 |
| `cell2mat` | 将元胞数组转换为数值数组 |
| `cell2struct` | 将元胞数组转换为结构体数组 |
| `cellstr` | 从字符数组创建字符串元胞数组 |
| `mat2cell` | 将数组转换为具有可能不同大小的单元格的单元格数组 |
| `num2cell` | 将数组转换为单元格大小一致的单元格数组 |
| `struct2cell` | 将结构体转换为元胞数组 |

## 数据类型的确定

MATLAB 提供了各种函数来识别变量的数据类型。

下表提供了用于确定变量数据类型的函数 -

| 函数 | 目的 |
| --- | --- |
| `is` | 检测状态 |
| `isa` | 确定输入是否是指定类的对象 |
| `iscell` | 判断输入是否为元胞数组 |
| `iscellstr` | 确定输入是否为字符串元胞数组 |
| `ischar` | 判断 item 是否为字符数组 |
| `isfield` | 判断输入是否为结构体数组字段 |
| `isfloat` | 判断输入是否为浮点数组 |
| `ishandle` | 对于 Handle Graphics 对象句柄为 `True` |
| `isinteger` | 判断输入是否为整数数组 |
| `isjava` | 判断输入是否是 Java 对象 |
| `islogical` | 判断输入是否为逻辑数组 |
| `isnumeric` | 判断输入是否为数值数组 |
| `isobject` | 确定输入是否为 MATLAB 对象 |
| `isreal` | 检查输入是否是真实数组 |
| `isscalar` | 确定输入是否为标量 |
| `isstr` | 判断输入是否为字符数组 |
| `isstruct` | 判断输入是否为结构体数组 |
| `isvector` | 判断输入是否为向量 |
| `class` | 确定对象的类别 |
| `validateattributes` | 检查数组的有效性 |
| `who` | 列出工作区中的变量，包括大小和类型 |

### 例子

使用以下代码创建脚本文件 -

[现场演示](http://tpcg.io/CeEcrD)

```
x = 3
isinteger(x)
isfloat(x)
isvector(x)
isscalar(x)
isnumeric(x)

x = 23.54
isinteger(x)
isfloat(x)
isvector(x)
isscalar(x)
isnumeric(x)

x = [1 2 3]
isinteger(x)
isfloat(x)
isvector(x)
isscalar(x)

x = 'Hello'
isinteger(x)
isfloat(x)
isvector(x)
isscalar(x)
isnumeric(x)
```

当您运行该文件时，它会产生以下结果 -

```
x = 3
ans = 0
ans = 1
ans = 1
ans = 1
ans = 1
x = 23.540
ans = 0
ans = 1
ans = 1
ans = 1
ans = 1
x =
          1          2          3
ans = 0
ans = 1
ans = 1
ans = 0
x = Hello
ans = 0
ans = 0
ans = 1
ans = 0
ans = 0
```