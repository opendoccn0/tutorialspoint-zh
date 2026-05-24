# Python - 更改列表项

* * *

列表是Python中的可变数据类型。这意味着，在对象存储到内存后，可以就地修改列表的内容。您可以在列表中给定索引位置分配新值

### 句法

```
list1[i] = newvalue

```

### 实施例1

在下面的代码中，我们更改给定列表的索引 2 处的值。

```
list3 = [1, 2, 3, 4, 5]
print ("Original list ", list3)
list3[2] = 10
print ("List after changing value at index 2: ", list3)

```

它将产生以下**输出**-

```
Original list [1, 2, 3, 4, 5]
List after changing value at index 2: [1, 2, 10, 4, 5]

```

您可以将列表中的多个连续项目替换为另一个子列表。

### 实施例2

在以下代码中，索引 1 和 2 处的项目被另一个子列表中的项目替换。

```
list1 = ["a", "b", "c", "d"]

print ("Original list: ", list1)

list2 = ['Y', 'Z']
list1[1:3] = list2

print ("List after changing with sublist: ", list1)

```

它将产生以下**输出**-

```
Original list: ['a', 'b', 'c', 'd']
List after changing with sublist: ['a', 'Y', 'Z', 'd']

```

### 实施例3

如果源子列表的项目多于要替换的切片，则将插入源中多余的项目。看一下下面的代码 -

```
list1 = ["a", "b", "c", "d"]
print ("Original list: ", list1)
list2 = ['X','Y', 'Z']
list1[1:3] = list2
print ("List after changing with sublist: ", list1)

```

它将产生以下**输出**-

```
Original list: ['a', 'b', 'c', 'd']
List after changing with sublist: ['a', 'X', 'Y', 'Z', 'd']

```

### 实施例4

如果要替换原始列表切片的子列表的项目较少，则匹配的项目将被替换，原始列表中的其余项目将被删除。

在下面的代码中，我们尝试将“b”和“c”替换为“Z”（比要替换的项少一项）。它导致 Z 替换 b 并删除 c。

```
list1 = ["a", "b", "c", "d"]
print ("Original list: ", list1)
list2 = ['Z']
list1[1:3] = list2
print ("List after changing with sublist: ", list1)

```

它将产生以下**输出**-

```
Original list: ['a', 'b', 'c', 'd']
List after changing with sublist: ['a', 'Z', 'd']

```