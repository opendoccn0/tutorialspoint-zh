# JavaScript - The Arrays Object

`Array` 对象让你可以在单个变量中存储多个值。它存储了一个固定大小的、相同类型元素的顺序集合。数组用于存储数据集合，但通常更有用的是将数组视为相同类型变量的集合。

## Syntax

使用以下语法创建 `Array` 对象：

```
var fruits = new Array( "apple", "orange", "mango" );
```

`Array` 参数是一个字符串或整数列表。当使用数组构造函数指定单个数字参数时，你指定了数组的初始长度。数组允许的最大长度是 4,294,967,295。

你可以通过简单地赋值来创建数组，如下所示：

```
var fruits = [ "apple", "orange", "mango" ];
```

你将使用序数来访问和设置数组内的值，如下所示。

```
fruits[0] is the first element
fruits[1] is the second element
fruits[2] is the third element
```

## Array Properties

以下是 `Array` 对象的属性及其描述。

| Sr.No. | Property & Description |
| :--- | :--- |
| 1 | [`constructor`](/javascript/array_constructor.htm) 返回创建该对象的数组函数的引用。 |
| 2 | `index` 该属性表示字符串中匹配项的基于零的索引。 |
| 3 | `input` 此属性仅存在于由正则表达式匹配创建的数组中。 |
| 4 | [`length`](/javascript/array_length.htm) 反映数组中的元素数量。 |
| 5 | [`prototype`](/javascript/object_prototype.htm) `prototype` 属性允许你向对象添加属性和方法。 |

在以下部分中，我们将通过一些示例来演示数组属性的用法。

## Array Methods

以下是 `Array` 对象的方法及其描述。

| Sr.No. | Method & Description |
| :--- | :--- |
| 1 | [`concat()`](/javascript/array_concat.htm) 返回一个由此数组与其他数组和/或值连接而成的新数组。 |
| 2 | [`every()`](/javascript/array_every.htm) 如果此数组中的每个元素都满足提供的测试函数，则返回 `true`。 |
| 3 | [`filter()`](/javascript/array_filter.htm) 创建一个新数组，其中包含此数组中所有能使提供的过滤函数返回 `true` 的元素。 |
| 4 | [`forEach()`](/javascript/array_foreach.htm) 对数组的每个元素调用一个函数。 |
| 5 | [`indexOf()`](/javascript/array_indexof.htm) 返回数组中第一个（最小的）等于指定值的元素的索引，如果未找到则返回 -1。 |
| 6 | [`join()`](/javascript/array_join.htm) 将数组的所有元素连接成一个字符串。 |
| 7 | [`lastIndexOf()`](/javascript/array_lastindexof.htm) 返回数组中最后一个（最大的）等于指定值的元素的索引，如果未找到则返回 -1。 |
| 8 | [`map()`](/javascript/array_map.htm) 创建一个新数组，其结果是对该数组的每个元素调用一个提供的函数。 |
| 9 | [`pop()`](/javascript/array_pop.htm) 从数组中移除最后一个元素并返回该元素。 |
| 10 | [`push()`](/javascript/array_push.htm) 将一个或多个元素添加到数组的末尾并返回数组的新长度。 |
| 11 | [`reduce()`](/javascript/array_reduce.htm) 对数组的两个值（从左到右）同时应用一个函数，将其简化为单个值。 |
| 12 | [`reduceRight()`](/javascript/array_reduceright.htm) 对数组的两个值（从右到左）同时应用一个函数，将其简化为单个值。 |
| 13 | [`reverse()`](/javascript/array_reverse.htm) 反转数组中元素的顺序——第一个成为最后一个，最后一个成为第一个。 |
| 14 | [`shift()`](/javascript/array_shift.htm) 从数组中移除第一个元素并返回该元素。 |
| 15 | [`slice()`](/javascript/array_slice.htm) 提取数组的一部分并返回一个新数组。 |
| 16 | [`some()`](/javascript/array_some.htm) 如果此数组中至少有一个元素满足提供的测试函数，则返回 `true`。 |
| 17 | [`toSource()`](/javascript/array_tosource.htm) 代表对象的源代码。 |
| 18 | [`sort()`](/javascript/array_sort.htm) 对数组的元素进行排序。 |
| 19 | [`splice()`](/javascript/array_splice.htm) 添加和/或删除数组中的元素。 |
| 20 | [`toString()`](/javascript/array_tostring.htm) 返回表示数组及其元素的字符串。 |
| 21 | [`unshift()`](/javascript/array_unshift.htm) 将一个或多个元素添加到数组的前面并返回数组的新长度。 |

在下面的部分中，我们将通过一些示例来演示数组方法的用法。