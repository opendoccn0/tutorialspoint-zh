# 批处理脚本 - 数组

* * *

数组在批处理脚本中并未明确定义为类型，但可以实现。在批处理脚本中实现数组时需要注意以下事项。

*   数组的每个元素都需要使用 set 命令来定义。
*   需要“for”循环来迭代数组的值。

## 创建数组

使用以下 set 命令创建数组。

```
set a[0]=1

```

其中 0 是数组的索引，1 是分配给数组第一个元素的值。

实现数组的另一种方法是定义值列表并迭代该值列表。以下示例展示了如何实现这一点。

### 例子

```
@echo off 
set list=1 2 3 4 
(for %%a in (%list%) do ( 
   echo %%a 
))

```

### 输出

上述命令产生以下输出。

```
1
2
3
4

```

## 访问数组

您可以使用下标语法从数组中检索值，在数组名称后面的方括号内传递要检索的值的索引。

### 例子

```
@echo off 
set a[0]=1 
echo %a[0]%

```

在这个例子中，索引从0开始，这意味着可以使用索引为0来访问第一个元素，可以使用索引为1来访问第二个元素，依此类推。让我们检查以下示例来创建、初始化和访问数组 -

```
@echo off
set a[0]=1 
set a[1]=2 
set a[2]=3 
echo The first element of the array is %a[0]% 
echo The second element of the array is %a[1]% 
echo The third element of the array is %a[2]%

```

上述命令产生以下输出。

```
The first element of the array is 1 
The second element of the array is 2 
The third element of the array is 3

```

## 修改数组

要将元素添加到数组末尾，可以使用 set 元素以及数组元素的最后一个索引。

### 例子

```
@echo off 
set a[0]=1  
set a[1]=2  
set a[2]=3 
Rem Adding an element at the end of an array 
Set a[3]=4 
echo The last element of the array is %a[3]%

```

上述命令产生以下输出。

```
The last element of the array is 4

```

您可以通过在给定索引处分配新值来修改数组的现有元素，如下例所示 -

```
@echo off 
set a[0]=1 
set a[1]=2  
set a[2]=3 
Rem Setting the new value for the second element of the array 
Set a[1]=5 
echo The new value of the second element of the array is %a[1]%

```

上述命令产生以下输出。

```
The new value of the second element of the array is 5

```

## 迭代数组

迭代数组是通过使用“for”循环并遍历数组的每个元素来实现的。以下示例显示了实现数组的简单方法。

```
@echo off 
setlocal enabledelayedexpansion 
set topic[0]=comments 
set topic[1]=variables 
set topic[2]=Arrays 
set topic[3]=Decision making 
set topic[4]=Time and date 
set topic[5]=Operators 

for /l %%n in (0,1,5) do ( 
   echo !topic[%%n]! 
)

```

关于上述程序需要注意以下事项 -

*   数组的每个元素都需要使用 set 命令专门定义。

*   带有 /L 参数的“for”循环用于在范围内移动，用于迭代数组。

### 输出

上述命令产生以下输出。

```
Comments 
variables 
Arrays 
Decision making 
Time and date 
Operators

```

## 数组的长度

数组的长度是通过迭代数组中的值列表来确定的，因为没有直接的函数来确定数组中的元素数量。

```
@echo off 
set Arr[0]=1 
set Arr[1]=2 
set Arr[2]=3 
set Arr[3]=4 
set "x = 0" 
:SymLoop 

if defined Arr[%x%] ( 
   call echo %%Arr[%x%]%% 
   set /a "x+=1"
   GOTO :SymLoop 
)
echo "The length of the array is" %x%

```

### 输出

输出 上述命令产生以下输出。

```
1
2
3
4
"The length of the array is" 4

```

## 在数组中创建结构

结构也可以在批处理文件中实现，使用一点额外的编码来实现。以下示例展示了如何实现这一点。

### 例子

```
@echo off 
set obj[0].Name=Joe 
set obj[0].ID=1 
set obj[1].Name=Mark 
set obj[1].ID=2 
set obj[2].Name=Mohan 
set obj[2].ID=3 
FOR /L %%i IN (0 1 2) DO  (
   call echo Name = %%obj[%%i].Name%%
   call echo Value = %%obj[%%i].ID%%
)

```

关于上述代码，需要注意以下关键事项。

*   使用 set 命令定义的每个变量都有 2 个与数组的每个索引关联的值。

*   变量**i**设置为 0，以便我们可以循环遍历该结构，将数组的长度设置为 3。

*   我们总是检查 i 的值是否等于**len**的值，如果不等于，我们循环执行代码。

*   我们可以使用 obj[%i%] 表示法访问结构的每个元素。

### 输出

上述命令产生以下输出。

```
Name=Joe 
Value=1 
Name=Mark 
Value=2 
Name=Mohan 
Value=3

```