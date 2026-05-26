# Python - 元组

元组是不可变的 Python 对象的序列。元组是序列，就像列表一样。元组和列表之间的区别在于，与列表不同，元组不能更改，并且元组使用括号，而列表使用方括号。

创建元组就像放置不同的逗号分隔值一样简单。您也可以选择将这些逗号分隔值放在括号之间。

### 例如

```python
tup1 = ('physics', 'chemistry', 1997, 2000);
tup2 = (1, 2, 3, 4, 5 );
tup3 = "a", "b", "c", "d";
```

空元组被写成两个不包含任何内容的括号 -

```python
tup1 = ();
```

要编写包含单个值的元组，即使只有一个值，也必须包含逗号 -

```python
tup1 = (50,);
```

与字符串索引一样，元组索引从 0 开始，并且可以对它们进行切片、连接等。

## 访问元组中的值

要访问元组中的值，请使用方括号与索引一起进行切片，以获得该索引处可用的值。

### 例如

```python
#!/usr/bin/python

tup1 = ('physics', 'chemistry', 1997, 2000);
tup2 = (1, 2, 3, 4, 5, 6, 7 );
print ("tup1[0]: ", tup1[0])
print ("tup2[1:5]: ", tup2[1:5])
```

执行上述代码时，会产生以下结果 -

```
tup1[0]:  physics
tup2[1:5]:  [2, 3, 4, 5]
```

## 更新元组

元组是不可变的，这意味着您无法更新或更改元组元素的值。您可以使用现有元组的一部分来创建新元组，如下例所示 -

```python
#!/usr/bin/python

tup1 = (12, 34.56);
tup2 = ('abc', 'xyz');

# Following action is not valid for tuples
# tup1[0] = 100;

# So let's create a new tuple as follows
tup3 = tup1 + tup2;
print (tup3);
```

执行上述代码时，会产生以下结果 -

```
(12, 34.56, 'abc', 'xyz')
```

## 删除元组元素

删除单个元组元素是不可能的。当然，将另一个元组放在一起并丢弃不需要的元素并没有什么问题。

要显式删除整个元组，只需使用``del``语句。

### 例如

```python
#!/usr/bin/python

tup = ('physics', 'chemistry', 1997, 2000);
print (tup);
del tup;
print ("After deleting tup : ");
print (tup);
```

**注意** - 引发异常，这是因为``del tup``元组不再存在。

这会产生以下结果 -

```
('physics', 'chemistry', 1997, 2000)
After deleting tup :
Traceback (most recent call last):
   File "test.py", line 9, in <module>
      print tup;
NameError: name 'tup' is not defined
```

## 基本元组操作

元组对 `+` 和 `*` 运算符的响应与字符串非常相似；它们在这里也意味着连接和重复，只不过结果是一个新的元组，而不是一个字符串。

事实上，元组响应我们在前一章中对字符串使用的所有常规序列操作。

| Python 表达式 | 结果 | 描述 |
| :--- | :--- | :--- |
| `len((1,2,3))` | 3 | 长度 |
| `(1,2,3) + (4,5,6)` | (1, 2, 3, 4, 5, 6) | 连接 |
| `("Hi!",) * 4` | ('Hi!', 'Hi!', 'Hi!', 'Hi!') | 重复 |
| `3 in (1,2,3)` | True | 成员测试 |
| `for x in (1, 2, 3): print x,` | 1 2 3 | 迭代 |