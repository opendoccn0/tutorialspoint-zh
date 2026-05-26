# Python - 数组练习

## 实施例1

Python 程序查找数组中最大的数字 -

```python
import array as arr
a = arr.array('i', [10,5,15,4,6,20,9])
print (a)
largest = a[0]
for i in range(1, len(a)):
   if a[i]>largest:
      largest=a[i]
print ("Largest number:", largest)
```

它将产生以下输出-

```text
array('i', [10, 5, 15, 4, 6, 20, 9])
Largest number: 20
```

## 实施例2

Python 程序将一个数组中的所有偶数存储到另一个数组中 -

```python
import array as arr
a = arr.array('i', [10,5,15,4,6,20,9])
print (a)
b = arr.array('i')
for i in range(len(a)):
   if a[i]%2 == 0:
      b.append(a[i])
print ("Even numbers:", b)
```

它将产生以下输出-

```text
array('i', [10, 5, 15, 4, 6, 20, 9])
Even numbers: array('i', [10, 4, 6, 20])
```

## 实施例3

用于查找 Python 数组中所有数字的平均值的 Python 程序 -

```python
import array as arr
a = arr.array('i', [10,5,15,4,6,20,9])
print (a)
s = 0
for i in range(len(a)):
   s+=a[i]
avg = s/len(a)
print ("Average:", avg)

# Using sum() function
avg = sum(a)/len(a)
print ("Average:", avg)
```

它将产生以下输出-

```text
array('i', [10, 5, 15, 4, 6, 20, 9])
Average: 9.857142857142858
Average: 9.857142857142858
```

## 锻炼计划

*   Python程序求数组中每个数字与所有数字的平均值之间的差异
*   将字符串转换为数组的Python程序
*   Python 程序将一个数组一分为二，一个数组中存储偶数，另一个数组中存储奇数。
*   对数组执行插入排序的 Python 程序。
*   Python 程序存储给定数组中每个字符的 Unicode 值。