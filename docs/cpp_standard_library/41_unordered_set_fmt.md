# C++ 库 -

## 介绍

它是一个关联容器，不按特定顺序存储唯一元素，并且允许根据单个元素的值快速检索各个元素。

## 定义

以下是 `std::unordered_set` 的定义

```
template < class Key,                        
           class Hash = hash<Key>,        
           class Pred = equal_to<Key>,    
           class Alloc = allocator<Key>   
           > class unordered_set;
```

## 参数

*   `Key` - 它定义元素的类型。
*   `Hash` - 它是一个一元函数对象。
*   `Pred` - 它是一个二元谓词，采用与元素类型相同的两个参数并返回一个布尔值。
*   `Alloc` - 它定义了 `allocator` 的类型。

## 成员类型

以下成员类型可以用作成员函数的参数或返回类型。

| 成员类型 | 定义 | 笔记 |
| :--- | :--- | :--- |
| `key_type` | 它是第一个模板参数（`Key`） |  |
| `value_type` | 它是第一个模板参数（`Key`） | 与 `key_type` 相同 |
| `hasher` | 这是第二个模板参数（`Hash`） | 默认为：`hash<key_type>` |
| `key_equal` | 这是第三个模板参数（`Pred`） | 默认为：`equal_to<key_type>` |
| `allocator_type` | 它是第四个模板参数（`Alloc`） | 默认为：`allocator<value_type>` |
| `reference` | `allocator::reference` |  |
| `const_reference` | `allocator::const_reference` |  |
| `pointer` | `allocator::pointer` | 对于默认分配器：`value_type*` |
| `const_pointer` | `allocator::const_pointer` | 对于默认分配器：`const value_type*` |
| `iterator` | `const value_type` 的前向迭代器 | 可转换为 `const_iterator` |
| `const_iterator` | `const value_type` 的前向迭代器 |  |
| `local_iterator` | `const value_type` 的前向迭代器 | 可转换为 `const_local_iterator` |
| `const_local_iterator` | `const value_type` 的前向迭代器 |  |
| `size_type` | 无符号整型 | 通常与 `size_t` 相同 |
| `difference_type` | 有符号整数类型 | 通常与 `ptrdiff_t` 相同 |

## 成员函数

以下是成员函数列表

| No. | 方法及说明 |
| :--- | :--- |
| 1 | [`（构造函数）`](/cpp_standard_library/cpp_unordered_set_constructor.htm) 它构造 `unordered_set`。 |
| 2 | [`（析构函数）`](/cpp_standard_library/cpp_unordered_set_destructor.htm) 它破坏了 `unordered_set`。 |
| 3 | [`运算符=`](/cpp_standard_library/cpp_unordered_set_equal_operator.htm) 它用于分配内容。 |

## 容量

| No. | 容量及描述 |
| :--- | :--- |
| 1 | [`empty()`](/cpp_standard_library/cpp_unordered_set_empty.htm) 用于测试容器是否为空。 |
| 2 | [`size()`](/cpp_standard_library/cpp_unordered_set_size.htm) 它返回容器大小。 |
| 3 | [`max_size()`](/cpp_standard_library/cpp_unordered_set_max_size.htm) 它返回最大尺寸。 |

## 迭代器

| No. | 迭代器和描述 |
| :--- | :--- |
| 1 | [`begin()`](/cpp_standard_library/cpp_unordered_set_begin.htm) 它将迭代器返回到开头。 |
| 2 | [`end()`](/cpp_standard_library/cpp_unordered_set_end.htm) 它返回迭代器结束。 |
| 3 | [`cbegin()`](/cpp_standard_library/cpp_unordered_set_cbegin.htm) 它将 `const_iterator` 返回到开头。 |
| 4 | [`cend()`](/cpp_standard_library/cpp_unordered_set_cend.htm) 它返回 `const_iterator` 结束。 |

## 元素查找

| No. | 元素查找和描述 |
| :--- | :--- |
| 1 | [`find()`](/cpp_standard_library/cpp_unordered_set_find.htm) 它用于获取元素的迭代器。 |
| 2 | [`count()`](/cpp_standard_library/cpp_unordered_set_count.htm) 它用于对具有特定键的元素进行计数。 |
| 3 | [`equal_range()`](/cpp_standard_library/cpp_unordered_set_equal_range.htm) 它用于获取具有特定键的元素范围。 |

## 修饰符

| No. | 修饰符和描述 |
| :--- | :--- |
| 1 | [`emplace()`](/cpp_standard_library/cpp_unordered_set_emplace.htm) 它用于构造和插入元素。 |
| 2 | [`emplace_hint()`](/cpp_standard_library/cpp_unordered_set_emplace_hint.htm) 它用于构造和插入带有提示的元素。 |
| 3 | [`insert()`](/cpp_standard_library/cpp_unordered_set_insert.htm) 它用于插入元素。 |
| 4 | [`erase()`](/cpp_standard_library/cpp_unordered_set_erase.htm) 它用于擦除元素。 |
| 5 | [`clear()`](/cpp_standard_library/cpp_unordered_set_clear.htm) 它用于清除内容。 |
| 6 | [`swap()`](/cpp_standard_library/cpp_unordered_set_swap.htm) 它用于交换内容。 |

## 桶

| No. | 桶和描述 |
| :--- | :--- |
| 1 | [`bucket_count()`](/cpp_standard_library/cpp_unordered_set_bucket_count.htm) 它返回桶的数量。 |
| 2 | [`max_bucket_count()`](/cpp_standard_library/cpp_unordered_set_max_bucket_count.htm) 它返回最大桶数。 |
| 3 | [`bucket_size()`](/cpp_standard_library/cpp_unordered_set_bucket_size.htm) 它返回存储桶大小。 |
| 4 | [`bucket()`](/cpp_standard_library/cpp_unordered_set_bucket_buket.htm) 它定位元素的存储桶。 |

## 哈希策略

| No. | 哈希策略和描述 |
| :--- | :--- |
| 1 | [`load_factor()`](/cpp_standard_library/cpp_unordered_set_load_factor.htm) 它返回负载因子。 |
| 2 | [`max_load_factor()`](/cpp_standard_library/cpp_unordered_set_max_load_factor.htm) 它用于获取或设置最大负载系数。 |
| 3 | [`rehash()`](/cpp_standard_library/cpp_unordered_set_rehash.htm) 它用于设置桶的数量。 |
| 4 | [`reserve()`](/cpp_standard_library/cpp_unordered_set_reserve.htm) 它提出了对备份容量变化的请求。 |

## 观察器

| No. | 观察者和描述 |
| :--- | :--- |
| 1 | [`hash_function()`](/cpp_standard_library/cpp_unordered_set_hash_function.htm) 它用于获取哈希函数。 |
| 2 | [`key_eq()`](/cpp_standard_library/cpp_unordered_set_key_eq.htm) 它用于获取关键等价谓词。 |
| 3 | [`get_allocator()`](/cpp_standard_library/cpp_unordered_get_allocator.htm) 它用于获取分配器。 |

## 非成员函数重载

| No. | 非成员函数重载及说明 |
| :--- | :--- |
| 1 | [`运算符（unordered_set）`](/cpp_standard_library/cpp_unordered_set_operators.htm) 它用于比较容器。 |
| 2 | [`交换（unordered_set）`](/cpp_standard_library/cpp_unordered_set_swap.htm) 它交换两个 `unordered_set` 容器的内容。 |

## 预定义迭代器

| No. | 非成员函数重载及说明 |
| :--- | :--- |
| 1 | [`运算符（unordered_set）`](/cpp_standard_library/cpp_unordered_set_operators.htm) 它用于比较容器。 |
| 2 | [`交换（unordered_set）`](/cpp_standard_library/cpp_unordered_set_swap.htm) 它交换两个 `unordered_set` 容器的内容。 |