# C++ 库 - `<位集>`

## 介绍

`Bitset` 表示 `N` 位的固定大小序列，并存储值 `0` 或 `1`。`0` 表示值为假或位未设置，`1` 表示值为真或位已设置。`Bitset` 类模拟节省空间的布尔值数组，其中每个元素仅占用一位。

由于它模拟数组，因此它的索引也从第 `0` 个位置开始。可以使用下标运算符访问位集中的各个位。例如，要访问位集 `foo` 的第一个元素，请使用 `foo[0]`。

`Bitset` 类提供了从整数和字符串创建位集的构造函数。位集的大小在编译时是固定的。`STL` 提供了 `vector<bool>` 类，该类提供动态调整大小功能。

## 定义

以下是 `<bitset>` 头文件中 `std::bitset` 的定义

```cpp
template <size_t N> class bitset;
```

## 参数

`N` - 位集的大小。

## 会员类型

以下成员类型可以用作成员函数的参数或返回类型。

| 先生。 | 会员类型 | 定义 |
| --- | --- | --- |
| 1 | `参考` | 代表对位的引用的代理类。 |

## `<bitset>` 中的函数

下面是 `<bitset>` 标头中所有方法的列表。

### 构造函数

| 先生。 | 方法及说明 |
| --- | --- |
| 1 | [`位集::位集()`](/cpp_standard_library/cpp_bitset_default_constructor.htm) 构造位集容器并将其初始化为零。 |
| 2 | [`位集::位集()`](/cpp_standard_library/cpp_bitset_integer_value_constructor.htm) 构造 `bitset` 容器并使用 `val` 的位值对其进行初始化。 |
| 3 | [`位集::位集()`](/cpp_standard_library/cpp_bitset_string_constructor.htm) 从 `C++` 字符串对象构造并初始化一个位集容器。 |
| 4 | [`位集::位集()`](/cpp_standard_library/cpp_bitset_c_string_constructor.htm) 从 `c` 样式字符串构造并初始化一个位集容器。 |

### 会员等级

| 先生。 | 方法及说明 |
| --- | --- |
| 1 | [`位集::参考()`](/cpp_standard_library/cpp_bitset_reference.htm) 这是嵌入式类，它提供可以从 `std::bitset::operator[]` 返回的左值。 |

### 位集运算符

| 先生。 | 方法及说明 |
| --- | --- |
| 1 | [`位集::运算符&=`](/cpp_standard_library/cpp_bitset_operator_biwise_and_self.htm) 对当前位集对象执行按位与运算。 |
| 2 | [`位集::运算符&#124;=`](/cpp_standard_library/cpp_bitset_operator_bitwise_or_self.htm) 对当前位集对象执行按位或运算。 |
| 3 | [`位集::运算符^=`](/cpp_standard_library/cpp_bitset_operator_bitwise_xor_self.htm) 对当前位集对象执行按位异或运算。 |
| 4 | [`位集::运算符<<=`](/cpp_standard_library/cpp_bitset_operator_left_shift_self.htm) 对当前位集对象执行按位左移操作。 |
| 5 | [`位集::运算符>>=`](/cpp_standard_library/cpp_bitset_operator_right_shift_self.htm) 对当前位集对象执行按位右移操作。 |
| 6 | [`位集::运算符~`](/cpp_standard_library/cpp_bitset_opertor_bitwise_not.htm) 对位集执行按位 `NOT` 运算。 |
| 7 | [`位集::运算符<<`](/cpp_standard_library/cpp_bitset_operator_left_shift.htm) 对位集执行按位左移操作。 |
| 8 | [`位集::运算符>>`](/cpp_standard_library/cpp_bitset_operator_right_shift.htm) 对位集执行按位右移操作。 |
| 9 | [`位集::运算符==`](/cpp_standard_library/cpp_bitset_operator_equal_to.htm) 测试两个位集是否相等。 |
| 10 | [`位集::运算符！=`](/cpp_standard_library/cpp_bitset_operator_not_equal_to.htm) 测试两个位集是否相等。 |
| 11 | [`位集::运算符&`](/cpp_standard_library/cpp_bitset_operator_bitwise_and.htm) 对位集执行按位与运算。 |
| 12 | [`位集::运算符&#124;`](/cpp_standard_library/cpp_bitset_operator_bitwise_or.htm) 对位集执行按位或运算。 |
| 13 | [`位集::运算符^`](/cpp_standard_library/cpp_bitset_operator_bitwise_xor.htm) 对位集执行按位异或运算。 |
| 14 | [`位集::运算符>>`](/cpp_standard_library/cpp_bitset_operator_extraction.htm) 从 `is` 中提取最多 `N` 位并将其存储到另一个位集 `x` 中。 |
| 15 | [`位集::运算符>>`](/cpp_standard_library/cpp_bitset_operator_insertion.htm) 将位集 `x` 插入字符流 `os`。 |

### 会员功能

| 先生。 | 方法及说明 |
| --- | --- |
| 1 | [`位集::全部()`](/cpp_standard_library/cpp_bitset_all.htm) 测试 `bitset` 中的所有位是否已设置。 |
| 2 | [`位集::任意()`](/cpp_standard_library/cpp_bitset_any.htm) 测试是否设置了 `bitset` 中的至少一位。 |
| 3 | [`位集::计数()`](/cpp_standard_library/cpp_bitset_count.htm) 计算 `bitset` 中设置的位数。 |
| 4 | [`bitset::flip()`](/cpp_standard_library/cpp_bitset_flip_all.htm) `所有位` 切换位集中的所有位。 |
| 5 | [`bitset::flip()`](/cpp_standard_library/cpp_bitset_flip_single.htm) `单个位` 切换位集中的单个位。 |
| 6 | [`位集::无()`](/cpp_standard_library/cpp_bitset_none.htm) 测试所有位是否未设置。 |
| 7 | [`bitset::operator[]`](/cpp_standard_library/cpp_bitset_operator_subscript_bool.htm) `布尔版本` 返回位置 `pos` 处的位值。 |
| 8 | [`bitset::operator[]`](/cpp_standard_library/cpp_bitset_operator_subscript_reference.htm) `参考版本` 返回位置 `pos` 处的位的引用。 |
| 9 | [`bitset::reset()`](/cpp_standard_library/cpp_bitset_reset_all.htm) `所有位` 将 `bitset` 的所有位重置为零。 |
| 10 | [`bitset::reset()`](/cpp_standard_library/cpp_bitset_reset_single.htm) `单个位` 将 `bitset` 的单个位重置为零。 |
| 11 | [`bitset::set()`](/cpp_standard_library/cpp_bitset_set_all.htm) `所有位` 将 `bitset` 中的所有位设置为 `1`。 |
| 12 | [`bitset::set()`](/cpp_standard_library/cpp_bitset_set_single.htm) `单个位` 将 `bitset` 中的单个位设置为 `1` 或 `0`。 |
| 13 | [`位集::大小()`](/cpp_standard_library/cpp_bitset_size.htm) 报告位集的大小。 |
| 14 | [`位集::测试()`](/cpp_standard_library/cpp_bitset_test.htm) 测试第 `N` 位是否已设置。 |
| 15 | [`位集::to_string()`](/cpp_standard_library/cpp_bitset_to_string.htm) 将位集对象转换为字符串对象。 |
| 16 | [`位集::to_ullong()`](/cpp_standard_library/cpp_bitset_to_ullong.htm) 将 `bitset` 转换为 `unsigned long long`。 |
| 17 | [`位集::to_ulong()`](/cpp_standard_library/cpp_bitset_to_ulong.htm) 将 `bitset` 转换为 `unsigned long`。 |

### 非成员函数

| 先生。 | 方法及说明 |
| --- | --- |
| 1 | [`位集::哈希()`](/cpp_standard_library/cpp_bitset_hash.htm) 根据提供的位集返回哈希值。 |