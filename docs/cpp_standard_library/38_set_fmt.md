# C++ 库 - `<set>`

## 介绍

集合是一个关联容器，其中包含一组已排序的 `Key` 类型的唯一对象。每个元素只能出现一次，因此不允许重复。

关联容器有四种：集合、多重集合、映射和多重映射。

集合中元素的值一旦进入容器就无法修改，即元素始终是 `const`。但它们可以插入容器或从容器中取出。

`set` 容器在通过键访问各个元素时通常比 `unordered_set` 容器慢，但它们允许根据子集的顺序直接迭代。

## 定义

以下是 `<set>` 头文件中 `std::set` 的定义

```cpp
template < 
    class Key,
    class Compare = std::less<Key>,
    class Allocator = std::allocator<Key>
> class set;
```

## 参数

*   `Key` - 所包含元素的类型。
    键可以由任何其他数据类型（包括用户定义类型）代替。

## 成员类型

以下成员类型可以用作成员函数的参数或返回类型。

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | `key_type` | `Key` |
| 2 | `value_type` | `Key` |
| 3 | `reference` | `Allocator::reference` (`value_type&`) |
| 4 | `const_reference` | `Allocator::const_reference` (`const value_type&`) |
| 5 | `pointer` | `Allocator::pointer` (`std::allocator_traits<Allocator>::pointer`) |
| 6 | `const_pointer` | `Allocator::const_pointer` (`std::allocator_traits<Allocator>::const_pointer`) |
| 7 | `iterator` | 双向迭代器 |
| 8 | `const_iterator` | 常量双向迭代器 |
| 9 | `reverse_iterator` | `std::reverse_iterator<iterator>` |
| 10 | `const_reverse_iterator` | `std::reverse_iterator<const_iterator>` |
| 11 | `size_type` | 无符号整数类型 (`std::size_t`) |
| 12 | `difference_type` | 有符号整数类型 (`std::ptrdiff_t`) |
| 13 | `key_compare` | `Compare` |
| 14 | `value_compare` | `Compare` |
| 15 | `allocator_type` | `Allocator` |

## 来自 `<set>` 的函数

下面是 `<set>` 标头中所有方法的列表。

### 成员函数

**默认成员函数**

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [默认构造函数](/cpp_standard_library/cpp_set_def_constructor.htm) 构造集合容器。 |
| 2 | [范围构造函数](/cpp_standard_library/cpp_set_ran_constructor.htm) 使用范围内容构造集合容器。 |
| 3 | [复制构造函数](/cpp_standard_library/cpp_set_copy_constructor.htm) 使用其他集合的副本构造集合容器。 |
| 4 | [移动构造函数](/cpp_standard_library/cpp_set_move_constructor.htm) 使用移动语义用其他集合的内容构造集合容器。 |
| 5 | [初始化列表构造函数](/cpp_standard_library/cpp_set_init_constructor.htm) 使用初始化器列表的内容构造集合容器。 |
| 6 | [（析构函数）](/cpp_standard_library/cpp_set_destructor.htm) 破坏设置的容器。 |
| 7 | [`运算符=`](/cpp_standard_library/cpp_set_operator=.htm) 将值分配给设置的容器。 |

### 迭代器

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`set::begin`](/cpp_standard_library/cpp_set_begin.htm) 将迭代器返回到开头。 |
| 2 | [`set::cbegin`](/cpp_standard_library/cpp_set_cbegin.htm) 将 `const` 迭代器返回到开头。 |
| 3 | [`set::end`](/cpp_standard_library/cpp_set_end.htm) 返回迭代器结束。 |
| 4 | [`set::cend`](/cpp_standard_library/cpp_set_cend.htm) 返回常量迭代器结束。 |
| 5 | [`set::rbegin`](/cpp_standard_library/cpp_set_rbegin.htm) 返回反向迭代器以反向开始。 |
| 6 | [`set::crbegin`](/cpp_standard_library/cpp_set_crbegin.htm) 返回 `const` 反向迭代器以反向开始。 |
| 7 | [`set::rend`](/cpp_standard_library/cpp_set_rend.htm) 返回反向迭代器到反向结束。 |
| 8 | [`set::crend`](/cpp_standard_library/cpp_set_crend.htm) 返回 `const` 反向迭代器以反向结束。 |

### 容量

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`set::empty`](/cpp_standard_library/cpp_set_empty.htm) 返回设置的容器是否为空。 |
| 2 | [`set::size`](/cpp_standard_library/cpp_set_size.htm) 返回集合容器中的元素数量。 |
| 3 | [`set::max_size`](/cpp_standard_library/cpp_set_max_size.htm) 返回集合容器可以容纳的最大元素数。 |

### 修饰符

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`set::clear`](/cpp_standard_library/cpp_set_clear.htm) 从集合容器中删除所有元素。 |
| 2 | [`set::insert`](/cpp_standard_library/cpp_set_insert.htm) 在集合容器中插入新元素。 |
| 3 | [`set::emplace`](/cpp_standard_library/cpp_set_emplace.htm) 如果新元素是唯一的，则将其插入到集合中。 |
| 4 | [`set::emplace_hint`](/cpp_standard_library/cpp_set_emplace_hint.htm) 如果新元素是唯一的，则在集合中插入新元素，并提示插入位置。 |
| 5 | [`set::erase`](/cpp_standard_library/cpp_set_erase.htm) 从集合容器中删除单个元素或一系列元素。 |
| 6 | [`set::swap`](/cpp_standard_library/cpp_set_swap.htm) 将容器的内容与另一组相同类型容器的内容进行交换。 |

### 查找

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`set::count`](/cpp_standard_library/cpp_set_count.htm) 返回集合容器中具有匹配值的元素的数量。 |
| 2 | [`set::find`](/cpp_standard_library/cpp_set_find.htm) 在 `set` 容器中搜索 `value`，如果找到则返回一个迭代器，否则返回一个迭代器 `set::end`。 |
| 3 | [`set::lower_bound`](/cpp_standard_library/cpp_set_lower_bound.htm) 返回一个迭代器，该迭代器指向集合容器中的第一个元素，该元素不被视为位于值之前。 |
| 4 | [`set::upper_bound`](/cpp_standard_library/cpp_set_upper_bound.htm) 返回一个迭代器，该迭代器指向集合容器中的第一个元素，该元素被视为在值之后。 |
| 5 | [`set::equal_range`](/cpp_standard_library/cpp_set_equal_range.htm) 返回范围的边界，该范围包括集合容器中与 `value` 等效的所有元素。 |

### 观察器

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`set::key_comp`](/cpp_standard_library/cpp_set_key_comp.htm) 返回设置容器使用的比较对象的副本。 |
| 2 | [`set::value_comp`](/cpp_standard_library/cpp_set_value_comp.htm) 返回设置容器使用的比较对象的副本。 |

### 分配器

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`set::get_allocator`](/cpp_standard_library/cpp_set_get_allocator.htm) 返回与设置容器关联的分配器对象的副本。 |