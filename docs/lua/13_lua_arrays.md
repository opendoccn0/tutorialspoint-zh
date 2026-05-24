# Lua - 数组

* * *

数组是对象的有序排列，可以是包含行集合的一维数组，也可以是包含多行和多列的多维数组。

在Lua中，数组是使用整数索引表来实现的。数组的大小不是固定的，它可以根据我们的要求增长，但受到内存限制。

## 一维数组

一维数组可以使用简单的表结构来表示，并且可以使用简单的**for**循环来初始化和读取。一个例子如下所示。

[*现场演示*](http://tpcg.io/Hy0IN1) *```
array = {"Lua", "Tutorial"}

for i = 0, 2 do
   print(array[i])
end

```

当我们运行上面的代码时，我们将得到以下输出。

```
nil
Lua
Tutorial

```

正如您在上面的代码中看到的，当我们尝试访问索引中不存在于数组中的元素时，它返回 nil。在Lua中，索引通常从索引1开始。但也可以在索引0及0以下创建对象。*使用负索引的数组如下所示，我们使用for*循环初始化数组。

[*现场演示*](http://tpcg.io/giXDN1) *```
array = {}

for i= -2, 2 do
   array[i] = i *2
end

for i = -2,2 do
   print(array[i])
end

```

当我们运行上面的代码时，我们将得到以下输出。

```
-4
-2
0
2
4

```

## 多维数组

多维数组可以通过两种方式实现。

*   数组的数组
*   通过操作索引的一维数组

下面使用数组的数组显示了 3\. 3 的多维数组的示例。

[*现场演示*](http://tpcg.io/zcuOx4) *```
-- Initializing the array
array = {}

for i=1,3 do
   array[i] = {}

   for j=1,3 do
      array[i][j] = i*j
   end

end

-- Accessing the array

for i=1,3 do

   for j=1,3 do
      print(array[i][j])
   end

end

```

当我们运行上面的代码时，我们将得到以下输出。

```
1
2
3
2
4
6
3
6
9

```

下面显示了使用操作索引的多维数组的示例。

[*现场演示*](http://tpcg.io/z0QGw9) *```
-- Initializing the array

array = {}

maxRows = 3
maxColumns = 3

for row=1,maxRows do

   for col=1,maxColumns do
      array[row*maxColumns +col] = row*col
   end

end

-- Accessing the array

for row=1,maxRows do

   for col=1,maxColumns do
      print(array[row*maxColumns +col])
   end

end

```

当我们运行上面的代码时，我们将得到以下输出。

```
1
2
3
2
4
6
3
6
9

```

正如您在上面的示例中看到的，数据是基于索引存储的。可以以稀疏的方式放置元素，这就是矩阵 Lua 实现的工作方式。由于 Lua 中不存储 nil 值，因此与其他编程语言中使用的特殊技术相比，Lua 中无需任何特殊技术就可以节省大量内存。****