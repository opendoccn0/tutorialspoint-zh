# C++ 库 - <字符串>

## 介绍

`String` 是一个类，字符串中的所有对象都表示字符序列。

## 宣言

以下是 `std::string` 的声明。

```cpp
typedef basic_string<char> string;
```

### C++11

```cpp
typedef basic_string<char> string;
```

### 会员类型

| 会员类型 | 定义 |
| --- | --- |
| `值类型` | `字符` |
| `特征类型` | `char_traits<字符>` |
| `分配器类型` | `分配器<字符>` |
| `参考` | `字符&` |
| `常量引用` | `常量字符&` |
| `指针` | `字符*` |
| `常量指针` | `常量字符*` |
| `迭代器` | `char`的随机访问迭代器（可转换为`const_iterator`） |
| `常量迭代器` | `const char`的随机访问迭代器 |
| `反向迭代器` | `反向迭代器<迭代器>` |
| `常量反向迭代器` | `反向迭代器<const_iterator>` |
| `差异类型` | `ptrdiff_t` |
| `尺码类型` | `尺寸_t` |

### 会员功能

| 先生。 | 会员功能及说明 |
| --- | --- |
| 1 | [（构造函数）](/cpp_standard_library/cpp_string_constructor.htm)它构造字符串对象。 |
| 2 | [（析构函数）](/cpp_standard_library/cpp_string_destructor.htm)它是一个字符串析构函数。 |
| 3 | [`运算符=`](/cpp_standard_library/cpp_string_operator_equal.htm)这是一个字符串赋值。 |

### 迭代器

| 先生。 | 迭代器和描述 |
| --- | --- |
| 1 | [`开始`](/cpp_standard_library/cpp_string_begin.htm)它将迭代器返回到开头。 |
| 2 | [`结尾`](/cpp_standard_library/cpp_string_end.htm)它返回迭代器结束。 |
| 3 | [`重新开始`](/cpp_standard_library/cpp_string_rbegin.htm)它返回反向迭代器以反向开始。 |
| 4 | [`撕裂`](/cpp_standard_library/cpp_string_rend.htm)它返回反向迭代器到反向结束。 |
| 5 | [`开始`](/cpp_standard_library/cpp_string_cbegin.htm)它将 `const_iterator` 返回到开头。 |
| 6 | [`森德`](/cpp_standard_library/cpp_string_cend.htm)它返回一个指向字符串末尾字符的 `const_iterator`。 |
| 7 | [`开始`](/cpp_standard_library/cpp_string_crbegin.htm)它返回 `const_reverse_iterator` 以反转开头。 |
| 8 | [`克伦德`](/cpp_standard_library/cpp_string_crend.htm)它返回 `const_reverse_iterator` 以反转结束。 |

### 容量

| 先生。 | 容量及描述 |
| --- | --- |
| 1 | [`尺寸`](/cpp_standard_library/cpp_string_size.htm)它返回字符串的长度。 |
| 2 | [`长度`](/cpp_standard_library/cpp_string_length.htm)它返回字符串的长度。 |
| 3 | [`最大尺寸`](/cpp_standard_library/cpp_string_max_size.htm)它返回字符串的最大大小。 |
| 4 | [`调整大小`](/cpp_standard_library/cpp_string_resize.htm)它调整字符串的大小。 |
| 5 | [`容量`](/cpp_standard_library/cpp_string_capacity.htm)它返回分配的存储空间的大小。 |
| 6 | [`预订`](/cpp_standard_library/cpp_string_reserve.htm)它要求改变容量。 |
| 7 | [`清除`](/cpp_standard_library/cpp_string_clear.htm)它清除字符串。 |
| 8 | [`空的`](/cpp_standard_library/cpp_string_empty.htm)它用于测试字符串是否为空。 |
| 9 | [`缩小以适合`](/cpp_standard_library/cpp_string_shrink_to_fit.htm)它用于收缩以适应。 |

### 元素访问

| 先生。 | 元素访问和描述 |
| --- | --- |
| 1 | [`操作员[]`](/cpp_standard_library/cpp_string_operator.htm)它用于获取字符串的字符。 |
| 2 | [`在`](/cpp_standard_library/cpp_string_at.htm)它用于获取字符串中的字符。 |
| 3 | [`后退`](/cpp_standard_library/cpp_string_back.htm)它用于访问最后一个字符。 |
| 4 | [`正面`](/cpp_standard_library/cpp_string_front.htm)它用于访问第一个字符。 |

### 修饰符

| 先生。 | 修改器和描述 |
| --- | --- |
| 1 | [`运算符+=`](/cpp_standard_library/cpp_string_operator_plus.htm)它附加到字符串。 |
| 2 | [`附加`](/cpp_standard_library/cpp_string_append.htm)它附加到字符串。 |
| 3 | [`推回`](/cpp_standard_library/cpp_string_push_back.htm)它将一个字符附加到字符串中。 |
| 4 | [`分配`](/cpp_standard_library/cpp_string_assign.htm)它用于将内容分配给字符串。 |
| 5 | [`插入`](/cpp_standard_library/cpp_string_insert.htm)它用于将值插入到字符串中。 |
| 6 | [`擦除`](/cpp_standard_library/cpp_string_erase.htm)它用于删除字符串中的字符。 |
| 7 | [`代替`](/cpp_standard_library/cpp_string_replace.htm)它用于替换字符串的一部分。 |
| 8 | [`交换`](/cpp_standard_library/cpp_string_swap.htm)它用于交换字符串值。 |
| 9 | [`弹出返回`](/cpp_standard_library/cpp_string_pop_back.htm)它用于删除最后一个字符。 |

### 字符串操作

| 先生。 | 字符串操作及说明 |
| --- | --- |
| 1 | [`c_str`](/cpp_standard_library/cpp_string_c_str.htm)它用于获取等效的 C 字符串。 |
| 2 | [`数据`](/cpp_standard_library/cpp_string_data.htm)它用于获取字符串数据。 |
| 3 | [`获取分配器`](/cpp_standard_library/cpp_string_get_allocator.htm)它用于获取分配器。 |
| 4 | [`复制`](/cpp_standard_library/cpp_string_copy.htm)它用于从字符串中复制字符序列。 |
| 5 | [`寻找`](/cpp_standard_library/cpp_string_find.htm)它用于查找字符串中的内容。 |
| 6 | [`寻找`](/cpp_standard_library/cpp_string_rfind.htm)它用于查找字符串中内容的最后一次出现。 |
| 7 | [`查找第一个`](/cpp_standard_library/cpp_string_find_first_of.htm)它用于查找字符串中的字符。 |
| 8 | [`查找最后一个`](/cpp_standard_library/cpp_string_find_last_of.htm)它用于从字符串末尾查找字符。 |
| 9 | [`查找第一个不是_of`](/cpp_standard_library/cpp_string_find_first_not_of.htm)它用于查找字符串中缺少的字符。 |
| 10 | [`查找最后一个不是的`](/cpp_standard_library/cpp_string_find_last_not_of.htm)它用于从字符串末尾查找不匹配的字符。 |
| 11 | [`子字符串`](/cpp_standard_library/cpp_string_substr.htm)它用于生成子字符串。 |
| 12 | [`比较`](/cpp_standard_library/cpp_string_compare.htm)它用于比较字符串。 |