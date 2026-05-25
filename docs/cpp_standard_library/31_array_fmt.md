# C++ 库 - `<array>`

## 介绍

数组是固定大小的序列容器。容器是保存相同类型数据的对象。序列容器严格按照线性顺序存储元素。

容器类使用隐式构造函数静态分配所需的内存。内存是在编译时分配的，因此数组大小不能在运行时缩小或扩展。数组内的所有元素都位于连续的内存位置。

## 定义

以下是 `<array>` 头文件中 `std::array` 的定义。

```
template < class T, size_t N >
class array;
```

## 参数

*   `T` - 所包含元素的类型。
    `T` 可以替换为任何其他数据类型，包括用户定义的类型。
*   `N` - 数组的大小。
    零大小的数组也是有效的。在这种情况下，`array.begin()` 和 `array.end()` 指向相同的位置。但是调用 `front()` 或 `back()` 的行为是未定义的。

## 成员类型

以下成员类型可以用作成员函数的参数或返回类型。

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | 值类型 | `T`（模板的第一个参数） |
| 2 | 引用 | `值类型&` |
| 3 | 常量引用 | `const 值类型&` |
| 4 | 指针 | `值类型*` |
| 5 | 常量指针 | `const 值类型*` |
| 6 | 迭代器 | `value_type` 的随机访问迭代器 |
| 7 | 常量迭代器 | `const value_type` 的随机访问迭代器 |
| 8 | 反向迭代器 | `std::reverse_iterator<迭代器>` |
| 9 | 常量反向迭代器 | `std::reverse_iterator<const_iterator>` |
| 10 | 尺寸类型 | `size_t` |
| 11 | 差异类型 | `ptrdiff_t` |

## 来自 `<array>` 的函数

下面是 `<array>` 标头中所有方法的列表。

### 成员函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`array::at`](/cpp_standard_library/cpp_array_at.htm) 返回对给定数组容器中位置 `N` 处存在的元素的引用。 |
| 2 | [`array::back`](/cpp_standard_library/cpp_array_back.htm) 返回对数组容器最后一个元素的引用。 |
| 3 | [`array::begin`](/cpp_standard_library/cpp_array_begin.htm) 返回一个指向数组开头的迭代器。 |
| 4 | [`array::cbegin`](/cpp_standard_library/cpp_array_cbegin.htm) 返回一个指向数组开头的常量迭代器。 |
| 5 | [`array::cend`](/cpp_standard_library/cpp_array_cend.htm) 返回一个常量迭代器，它指向数组的最后一个元素。 |
| 6 | [`array::crbegin`](/cpp_standard_library/cpp_array_crbegin.htm) 返回指向数组最后一个元素的常量反向迭代器。 |
| 7 | [`array::crend`](/cpp_standard_library/cpp_array_crend.htm) 返回一个指向过去末尾的常量反向迭代器。 |
| 8 | [`array::data`](/cpp_standard_library/cpp_array_data.htm) 返回指向数组容器的第一个元素的指针。 |
| 9 | [`array::empty`](/cpp_standard_library/cpp_array_empty.htm) 测试数组大小是否为零。 |
| 10 | [`array::end`](/cpp_standard_library/cpp_array_end.htm) 返回一个迭代器，它指向数组的最后一个元素。 |
| 11 | [`array::fill`](/cpp_standard_library/cpp_array_fill.htm) 将给定值设置为数组的所有元素。 |
| 12 | [`array::front`](/cpp_standard_library/cpp_array_front.htm) 返回对数组容器的第一个元素的引用。 |
| 13 | [`array::max_size`](/cpp_standard_library/cpp_array_max_size.htm) 返回数组容器可以容纳的最大元素数。 |
| 14 | [`array::operator[]`](/cpp_standard_library/cpp_array_operator[].htm) 返回对给定数组容器中位置 `N` 处存在的元素的引用。 |
| 15 | [`array::rbegin`](/cpp_standard_library/cpp_array_rbegin.htm) 返回指向数组最后一个元素的反向迭代器。 |
| 16 | [`array::rend`](/cpp_standard_library/cpp_array_rend.htm) 返回一个反向迭代器，该迭代器指向数组第一个元素之前的理论元素。 |
| 17 | [`array::size`](/cpp_standard_library/cpp_array_size.htm) 返回数组中存在的元素数。 |
| 18 | [`array::swap`](/cpp_standard_library/cpp_array_swap.htm) 交换两个数组的内容。 |

### 非成员重载函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`get(array)`](/cpp_standard_library/cpp_array_get.htm) 返回对数组容器的第 `I` 个元素的引用。 |
| 2 | [`operator==`](/cpp_standard_library/cpp_array_equal_to.htm) 测试两个容器是否相同。 |
| 3 | [`operator!=`](/cpp_standard_library/cpp_array_not_equal_to.htm) 测试两个容器是否不相同。 |
| 4 | [`operator<`](/cpp_standard_library/cpp_array_less_than.htm) 测试第一个数组容器是否小于第二个。 |
| 5 | [`operator<=`](/cpp_standard_library/cpp_array_less_than_or_equal_to.htm) 测试第一个数组容器是否小于或等于第二个数组容器。 |
| 6 | [`operator>`](/cpp_standard_library/cpp_array_greater_than.htm) 测试第一个数组容器是否大于第二个。 |
| 7 | [`operator>=`](/cpp_standard_library/cpp_array_greater_than_or_equal_to.htm) 测试第一个数组容器是否大于或等于第二个数组容器。 |

### 非成员专业化函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`tuple_element<array>`](/cpp_standard_library/cpp_array_tuple_element.htm) 使用类似元组的接口提供对数组元素类型的编译时类型索引访问。 |
| 2 | [`tuple_size<array>`](/cpp_standard_library/cpp_array_tuple_size.htm) 返回容器中存在的元素总数。 |