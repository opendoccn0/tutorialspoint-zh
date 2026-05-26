# Python - 列表练习

## 示例

### 示例 1

Python 程序用于查找给定列表中的唯一数字。

```python
L1 = [1, 9, 1, 6, 3, 4, 5, 1, 1, 2, 5, 6, 7, 8, 9, 2]
L2 = []
for x in L1:
   if x not in L2:
      L2.append(x)
print (L2)
```

它将产生以下`输出`：

```python
[1, 9, 6, 3, 4, 5, 2, 7, 8]
```

### 示例 2

Python 程序查找列表中所有数字的总和。

```python
L1 = [1, 9, 1, 6, 3, 4]
ttl = 0
for x in L1:
   ttl+=x
print ("Sum of all numbers Using loop:", ttl)
ttl = sum(L1)
print ("Sum of all numbers sum() function:", ttl)
```

它将产生以下`输出`：

```python
Sum of all numbers Using loop: 24
Sum of all numbers sum() function: 24
```

### 示例 3

Python 程序创建 5 个随机整数的列表。

```python
import random
L1 = []
for i in range(5):
   x = random.randint(0, 100)
   L1.append(x)
print (L1)
```

它将产生以下`输出`：

```python
[77, 3, 20, 91, 85]
```

## 练习计划

*   Python 程序从列表中删除所有奇数。
*   Python 程序根据每个单词中的字母数量对字符串列表进行排序。
*   Python 将列表中的非数字项编程到单独的列表中。
*   Python 程序创建代表字符串中每个字符的整数列表。
*   Python 程序查找两个列表中共有的数字。