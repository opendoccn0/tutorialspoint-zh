# C++ 标准库 - `<unordered_map>`

## unordered_map简介

无序映射是类似字典的数据结构。它是一个（键，值）对序列，其中每个唯一键仅与单个值相关联。它通常被称为`关联数组`。它可以根据键快速检索各个元素。它还实现了`直接访问运算符（下标运算符[]）`，它允许使用其键值作为参数直接访问映射值。

无序映射不会根据其键或映射值以任何特定顺序对其元素进行排序，而是根据其哈希值将其组织到存储桶中，以允许直接通过其键值快速访问各个元素。

通过键访问各个元素时，无序映射比映射表现更好。但对于范围迭代，它们的性能相当低。

## 定义

以下是 `<unordered_map>` 头文件中 `std::unordered_map` 的定义

```cpp
template < class Key,
           class T,
           class Hash = hash<Key>,
           class Pred = equal_to<Key>,
           class Alloc = allocator< pair<const Key,T> >
           > class unordered_map;
```

## 参数

*   `Key` - 密钥的类型。
*   `T` - 映射值的类型。
*   `Hash` - 一种一元函数对象类型，它采用 `key` 类型的对象作为参数，并基于它返回 `size_t` 类型的唯一值。
*   `Pred` - 一个二元谓词，其中两个 `键类型` 的参数并返回一个布尔值。
*   `Alloc` - 分配器对象的类型。

`T` 可以替换为任何其他数据类型，包括用户定义的类型。

## 成员类型

以下成员类型可以用作成员函数的参数或返回类型。

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | `key_type` | `Key`（模板的第一个参数） |
| 2 | `mapped_type` | `T`（模板的第二个参数） |
| 3 | `value_type` | `pair<const key_type,mapped_type>` |
| 4 | `hasher` | 第三个模板参数（默认为：`hash<key_type>`） |
| 5 | `key_equal` | 第四个模板参数（默认为：`equal_to<key_type>`） |
| 6 | `allocator_type` | `Alloc`（模板的第五个参数） |
| 7 | `reference` | `value_type&` |
| 8 | `const_reference` | `const value_type&` |
| 9 | `pointer` | `allocator_traits<Alloc>::pointer` |
| 10 | `const_pointer` | `allocator_traits<Alloc>::const_pointer` |
| 11 | `iterator` | `value_type` 的前向迭代器 |
| 12 | `const_iterator` | `const value_type` 的前向迭代器 |
| 13 | `local_iterator` | `value_type` 的前向迭代器 |
| 14 | `const_local_iterator` | `const value_type` 的前向迭代器 |
| 15 | `difference_type` | `ptrdiff_t` |
| 16 | `size_type` | `size_t` |

## `<unordered_map>` 头文件中的函数

下面是 `<unordered_map>` 标头中所有方法的列表。

### 构造函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`unordered_map::unordered_map`](/cpp_standard_library/cpp_unordered_map_default_constructor.htm) `默认构造函数` 构造一个具有零个元素的空 `unordered_map`。 |
| 2 | [`unordered_map::unordered_map`](/cpp_standard_library/cpp_unordered_map_copy_constructor.htm) `复制构造函数` 使用现有 `unordered_map` 中存在的每个元素的副本构造一个 `unordered_map`。 |
| 3 | [`unordered_map::unordered_map`](/cpp_standard_library/cpp_unordered_map_move_constructor.htm) `移动构造函数` 使用移动语义使用 `other` 的内容构造一个 `unordered_map`。 |
| 4 | [`unordered_map::unordered_map`](/cpp_standard_library/cpp_unordered_map_range_constructor.htm) `范围构造函数` 构造一个 `unordered_map`，其元素数量与第一个 `到` 最后一个范围内的元素数量相同。 |
| 5 | [`unordered_map::unordered_map`](/cpp_standard_library/cpp_unordered_map_initializer_list_constructor.htm) `初始化列表构造函数` 从初始化列表构造一个 `unordered_map`。 |

### 析构函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`unordered_map::~unordered_map`](/cpp_standard_library/cpp_unordered_map_destructor.htm) 通过释放内存来销毁 `unordered_map` 对象。 |

### 成员函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`unordered_map::at`](/cpp_standard_library/cpp_unordered_map_at.htm) 返回对与键 `k` 关联的映射值的引用。 |
| 2 | [`unordered_map::begin`](/cpp_standard_library/cpp_unordered_map_begin_container.htm) `容器迭代器` 返回一个引用 `unordered_map` 的第一个元素的迭代器。 |
| 3 | [`unordered_map::begin`](/cpp_standard_library/cpp_unordered_map_begin_bucket.htm) `桶迭代器` 返回一个迭代器，该迭代器指向其一个存储桶中的第一个元素。 |
| 4 | [`unordered_map::bucket`](/cpp_standard_library/cpp_unordered_map_bucket.htm) 返回键为 `k` 的元素所在的桶号。 |
| 5 | [`unordered_map::bucket_count`](/cpp_standard_library/cpp_unordered_map_bucket_count.htm) 返回 `unordered_map` 容器中的桶数。 |
| 6 | [`unordered_map::bucket_size`](/cpp_standard_library/cpp_unordered_map_bucket_size.htm) 返回第 `n` 个桶中存在的元素数量。 |
| 7 | [`unordered_map::cbegin`](/cpp_standard_library/cpp_unordered_map_cbegin_container.htm) `容器迭代器` 返回一个常量迭代器，它引用 `unordered_map` 的第一个元素。 |
| 8 | [`unordered_map::cbegin`](/cpp_standard_library/cpp_unordered_map_cbegin_bucket.htm) `桶迭代器` 返回一个常量迭代器，指向其存储桶中的第一个元素。 |
| 9 | [`unordered_map::cend`](/cpp_standard_library/cpp_unordered_map_cend_container.htm) `容器迭代器` 返回一个常量迭代器，它指向 `unordered_map` 的末尾元素。 |
| 10 | [`unordered_map::cend`](/cpp_standard_library/cpp_unordered_map_cend_bucket.htm) `桶迭代器` 返回一个常量迭代器，该迭代器指向其存储桶之一中的末尾元素。 |
| 11 | [`unordered_map::clear`](/cpp_standard_library/cpp_unordered_map_clear.htm) 通过删除所有元素来销毁 `unordered_map` 并将 `unordered_map` 的大小设置为零。 |
| 12 | [`unordered_map::count`](/cpp_standard_library/cpp_unordered_map_count.htm) 返回与键 `k` 关联的映射值的数量。 |
| 13 | [`unordered_map::emplace`](/cpp_standard_library/cpp_unordered_map_emplace.htm) 通过插入新元素来扩展容器。 |
| 14 | [`unordered_map::emplace_hint`](/cpp_standard_library/cpp_unordered_map_emplace_hint.htm) 使用提示作为元素位置在 `unordered_map` 中插入新元素。 |
| 15 | [`unordered_map::empty`](/cpp_standard_library/cpp_unordered_map_empty.htm) 测试 `unordered_map` 是否为空。 |
| 16 | [`unordered_map::end`](/cpp_standard_library/cpp_unordered_map_end_container.htm) `容器迭代器` 返回一个指向 `unordered_map` 中末尾元素的迭代器。 |
| 17 | [`unordered_map::end`](/cpp_standard_library/cpp_unordered_map_end_bucket.htm) `桶迭代器` 返回一个迭代器，该迭代器指向其存储桶之一中的末尾元素。 |
| 18 | [`unordered_map::equal_range`](/cpp_standard_library/cpp_unordered_map_equal_range.htm) 返回与特定键匹配的元素范围。 |
| 19 | [`unordered_map::erase`](/cpp_standard_library/cpp_unordered_map_erase_position.htm) `位置版本` 从位置删除 `unordered_map` 的单个元素。 |
| 20 | [`unordered_map::erase`](/cpp_standard_library/cpp_unordered_map_erase_key.htm) `键版本` 删除与键 `k` 关联的映射值。 |
| 21 | [`unordered_map::erase`](/cpp_standard_library/cpp_unordered_map_erase_range.htm) `范围版本` 从 `unordered_map` 中删除元素范围。 |
| 22 | [`unordered_map::find`](/cpp_standard_library/cpp_unordered_map_find.htm) 查找与键 `k` 关联的元素。 |
| 23 | [`unordered_map::get_allocator`](/cpp_standard_library/cpp_unordered_map_get_allocator.htm) 返回与 `unordered_map` 关联的分配器。 |
| 24 | [`unordered_map::hash_function`](/cpp_standard_library/cpp_unordered_map_hash_function.htm) 计算 `unordered_map` 容器使用的哈希函数对象。 |
| 25 | [`unordered_map::insert`](/cpp_standard_library/cpp_unordered_map_insert.htm) 通过在 `unordered_map` 中插入新元素来扩展容器。 |
| 26 | [`unordered_map::insert`](/cpp_standard_library/cpp_unordered_map_insert_move.htm) `移动版本` 通过在 `unordered_map` 中插入新元素来扩展容器。 |
| 27 | [`unordered_map::insert`](/cpp_standard_library/cpp_unordered_map_insert_hint.htm) `提示版本` 通过在 `unordered_map` 中插入新元素来扩展容器。 |
| 28 | [`unordered_map::insert`](/cpp_standard_library/cpp_unordered_map_insert_hint_move.htm) `移动和提示版本` 通过插入新元素来扩展 `unordered_map`。 |
| 29 | [`unordered_map::insert`](/cpp_standard_library/cpp_unordered_map_insert_range.htm) `范围版本` 通过在 `unordered_map` 中插入新元素来扩展容器。 |
| 30 | [`unordered_map::insert`](/cpp_standard_library/cpp_unordered_map_insert_initializer_list.htm) `初始值设定项列表版本` 通过从初始值设定项列表插入新元素来扩展映射。 |
| 31 | [`unordered_map::key_eq`](/cpp_standard_library/cpp_unordered_map_key_eq.htm) 返回比较键是否相等的函数。 |
| 32 | [`unordered_map::load_factor`](/cpp_standard_library/cpp_unordered_map_load_factor.htm) 返回 `unordered_map` 容器的当前负载因子。 |
| 33 | [`unordered_map::max_bucket_count`](/cpp_standard_library/cpp_unordered_map_max_bucket_count.htm) 返回 `unordered_map` 容器可以拥有的最大桶数。 |
| 34 | [`unordered_map::max_load_factor`](/cpp_standard_library/cpp_unordered_map_max_load_factor_get.htm) `获取版本` 返回 `unordered_map` 容器的当前最大负载因子。 |
| 35 | [`unordered_map::max_load_factor`](/cpp_standard_library/cpp_unordered_map_max_load_factor_set.htm) `设置版本` 为 `unordered_map` 容器分配新的负载因子。 |
| 36 | [`unordered_map::max_size`](/cpp_standard_library/cpp_unordered_map_max_size.htm) 返回 `unordered_map` 可以容纳的最大元素数。 |
| 37 | [`unordered_map::operator=`](/cpp_standard_library/cpp_unordered_map_operator_assignment_copy.htm) `复制版本` 通过替换旧内容将新内容分配给 `unordered_map`，并在必要时修改大小。 |
| 38 | [`unordered_map::operator=`](/cpp_standard_library/cpp_unordered_map_operator_assignment_move.htm) `移动版本` 将一个 `unordered_map` 的内容移动到另一个 `unordered_map` 中，并根据需要修改大小。 |
| 39 | [`unordered_map::operator=`](/cpp_standard_library/cpp_unordered_map_operator_assignment_initializer_list.htm) `initializer_list 版本` 将元素从初始值设定项列表复制到 `unordered_map`。 |
| 40 | [`unordered_map::operator[]`](/cpp_standard_library/cpp_unordered_map_operator_subscript_value.htm) 如果键 `k` 与容器中的元素匹配，则方法返回对该元素的引用。 |
| 41 | [`unordered_map::operator[]`](/cpp_standard_library/cpp_unordered_map_operator_subscript_move.htm) `移动版本` 如果键 `k` 与容器中的元素匹配，则方法返回对该元素的引用。 |
| 42 | [`unordered_map::rehash`](/cpp_standard_library/cpp_unordered_map_rehash.htm) 将容器中的桶数设置为 `n` 或更多。 |
| 43 | [`unordered_map::reserve`](/cpp_standard_library/cpp_unordered_map_reserve.htm) 将容器中的桶数设置为最适合包含至少 `n` 个元素。 |
| 44 | [`unordered_map::size`](/cpp_standard_library/cpp_unordered_map_size.htm) 返回 `unordered_map` 中存在的元素数。 |
| 45 | [`unordered_map::swap`](/cpp_standard_library/cpp_unordered_map_swap.htm) 与另一个 `unordered_map` 交换第一个 `unordered_map` 的内容。 |

### 非成员重载函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [unordered_map::运算符==](/cpp_standard_library/cpp_unordered_map_operator_equal_to.htm) 测试两个 `unordered_map` 是否相等。 |
| 2 | [unordered_map::运算符!=](/cpp_standard_library/cpp_unordered_map_operator_not_equal_to.htm) 测试两个 `unordered_map` 是否相等。 |
| 3 | [unordered_map::swap](/cpp_standard_library/cpp_unordered_map_swap_unordered_map.htm) 与另一个 `unordered_map` 交换第一个 `unordered_map` 的内容。 |

## unordered_multimap简介

`Unordered_multimap` 是类似字典的数据结构。它是一个（键，值）对的序列，其中不同的元素可以具有相同的键。具有相同键的元素被分组在同一个存储桶中，并且 `equal_range` 迭代器可以迭代所有这些元素。

`Unordered_multimap` 不会根据其键或映射值以任何特定顺序对其元素进行排序，而是根据其哈希值将其组织到存储桶中，以允许直接通过其键值快速访问各个元素。

## 定义

以下是 `<unordered_map>` 头文件中 `std::unordered_multimap` 的定义：

```cpp
template < class Key, 
           class T,
           class Hash = hash<Key>,
           class Pred = equal_to<Key>,
           class Alloc = allocator< pair<const Key,T> >
           > class unordered_multimap;
```

## 参数

*   `Key` - 键的类型。
*   `T` - 映射值的类型。
*   `Hash` - 一种一元函数对象类型，它采用 `Key` 类型的对象作为参数，并基于它返回 `size_t` 类型的唯一值。
*   `Pred` - 一个二元谓词，其中两个 `Key` 类型的参数并返回一个布尔值。
*   `Alloc` - 分配器对象的类型。

`T` 可以替换为任何其他数据类型，包括用户定义的类型。

## 成员类型

以下成员类型可以用作成员函数的参数或返回类型。

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | `key_type` | `Key`（模板的第一个参数） |
| 2 | `mapped_type` | `T`（模板的第二个参数） |
| 3 | `value_type` | `pair<const key_type, mapped_type>` |
| 4 | `hasher` | 第三个模板参数（默认为：`hash<key_type>`） |
| 5 | `key_equal` | 第四个模板参数（默认为：`equal_to<key_type>`） |
| 6 | `allocator_type` | `Alloc`（模板的第五个参数） |
| 7 | `reference` | `value_type&` |
| 8 | `const_reference` | `const value_type&` |
| 9 | `pointer` | `allocator_traits<Alloc>::pointer` |
| 10 | `const_pointer` | `allocator_traits<Alloc>::const_pointer` |
| 11 | `iterator` | 前向迭代器 |
| 12 | `const_iterator` | 前向迭代器 |
| 13 | `local_iterator` | 前向迭代器 |
| 14 | `const_local_iterator` | 前向迭代器 |
| 15 | `difference_type` | `ptrdiff_t` |
| 16 | `size_type` | `size_t` |

## 来自 `<unordered_multimap>` 的函数

下面是 `<unordered_map>` 标头中所有方法的列表。

### 构造函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [unordered_multimap::unordered_multimap()](/cpp_standard_library/cpp_unordered_multimap_default_constructor.htm) `默认构造函数` 构造一个具有零个元素的空 `unordered_multimap`。 |
| 2 | [unordered_multimap::unordered_multimap()](/cpp_standard_library/cpp_unordered_multimap_copy_constructor.htm) `复制构造函数` 使用现有 `unordered_multimap` 中存在的每个元素的副本构造一个 `unordered_multimap`。 |
| 3 | [unordered_multimap::unordered_multimap()](/cpp_standard_library/cpp_unordered_multimap_move_constructor.htm) `移动构造函数` 使用移动语义使用 `other` 的内容构造一个 `unordered_multimap`。 |
| 4 | [unordered_multimap::unordered_multimap()](/cpp_standard_library/cpp_unordered_multimap_range_constructor.htm) `范围构造函数` 构造一个 `unordered_multimap`，其元素数量与 `first` 到 `last` 范围内的元素数量相同。 |
| 5 | [unordered_multimap::unordered_multimap()](/cpp_standard_library/cpp_unordered_multimap_initializer_list_constructor.htm) `初始化列表构造函数` 从初始化列表构造一个 `unordered_multimap`。 |

### 析构函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [unordered_multimap::~unordered_multimap()](/cpp_standard_library/cpp_unordered_multimap_destructor.htm) 通过释放内存来销毁 `unordered_multimap` 对象。 |

### 成员函数

| 序号 | 方法及说明 |
| --- | --- |
| 1 | [`unordered_multimap::begin()`](/cpp_standard_library/cpp_unordered_multimap_begin_container.htm) `容器迭代器`返回一个引用 `unordered_multimap` 的第一个元素的迭代器。 |
| 2 | [`unordered_multimap::begin()`](/cpp_standard_library/cpp_unordered_multimap_begin_bucket.htm) `桶迭代器`返回一个迭代器，该迭代器指向其一个存储桶中的第一个元素。 |
| 3 | [`unordered_multimap::bucket()`](/cpp_standard_library/cpp_unordered_multimap_bucket.htm)返回键为`k`的元素所在的桶号。 |
| 4 | [`unordered_multimap::bucket_count()`](/cpp_standard_library/cpp_unordered_multimap_bucket_count.htm)返回 `unordered_multimap` 容器中存在的存储桶数量。 |
| 5 | [`unordered_multimap::bucket_size()`](/cpp_standard_library/cpp_unordered_multimap_bucket_size.htm)返回第 `n` 个桶中存在的元素数量。 |
| 6 | [`unordered_multimap::cbegin()`](/cpp_standard_library/cpp_unordered_multimap_cbegin_container.htm) `容器迭代器`返回一个常量迭代器，它引用 `unordered_multimap` 的第一个元素。 |
| 7 | [`unordered_multimap::cbegin()`](/cpp_standard_library/cpp_unordered_multimap_cbegin_bucket.htm) `桶迭代器`返回一个常量迭代器，指向其存储桶中的第一个元素。 |
| 8 | [`unordered_multimap::cend()`](/cpp_standard_library/cpp_unordered_multimap_cend_container.htm) `容器迭代器`返回一个常量迭代器，它指向 `unordered_multimap` 的末尾元素。 |
| 9 | [`unordered_multimap::cend()`](/cpp_standard_library/cpp_unordered_multimap_cend_bucket.htm) `桶迭代器`返回一个常量迭代器，该迭代器指向其存储桶之一中的末尾元素。 |
| 10 | [`unordered_multimap::clear()`](/cpp_standard_library/cpp_unordered_multimap_clear.htm)通过删除所有元素来销毁 `unordered_multimap` 并将 `unordered_multimap` 的大小设置为零。 |
| 11 | [`unordered_multimap::count()`](/cpp_standard_library/cpp_unordered_multimap_count.htm)返回与键 `k` 关联的映射值的数量。 |
| 12 | [`unordered_multimap::emplace()`](/cpp_standard_library/cpp_unordered_multimap_emplace.htm)通过插入新元素来扩展容器。 |
| 13 | [`unordered_multimap::emplace_hint()`](/cpp_standard_library/cpp_unordered_multimap_emplace_hint.htm)使用提示作为元素位置在 `unordered_multimap` 中插入新元素。 |
| 14 | [`unordered_multimap::empty()`](/cpp_standard_library/cpp_unordered_multimap_empty.htm)测试 `unordered_multimap` 是否为空。 |
| 15 | [`unordered_multimap::end()`](/cpp_standard_library/cpp_unordered_multimap_end_container.htm) `容器迭代器`返回一个指向 `unordered_multimap` 中末尾元素的迭代器。 |
| 16 | [`unordered_multimap::end()`](/cpp_standard_library/cpp_unordered_multimap_end_bucket.htm) `桶迭代器`返回一个迭代器，该迭代器指向其存储桶之一中的末尾元素。 |
| 17 | [`unordered_multimap::equal_range()`](/cpp_standard_library/cpp_unordered_multimap_equal_range.htm)返回与特定键匹配的元素范围。 |
| 18 | [`unordered_multimap::erase()`](/cpp_standard_library/cpp_unordered_multimap_erase.htm) `位置版本`从位置删除 `unordered_multimap` 的单个元素。 |
| 19 | [`unordered_multimap::erase()`](/cpp_standard_library/cpp_unordered_multimap_erase_key.htm) `密钥版本`删除与键 `k` 关联的映射值。 |
| 20 | [`unordered_multimap::erase()`](/cpp_standard_library/cpp_unordered_multimap_erase_range.htm) `范围版本`从 `unordered_multimap` 中删除元素范围。 |
| 21 | [`unordered_multimap::find()`](/cpp_standard_library/cpp_unordered_multimap_find.htm)查找与键 `k` 关联的元素。 |
| 22 | [`unordered_multimap::get_allocator()`](/cpp_standard_library/cpp_unordered_multimap_get_allocator.htm)返回与 `unordered_multimap` 关联的分配器。 |
| 23 | [`unordered_multimap::hash_function()`](/cpp_standard_library/cpp_unordered_multimap_hash_function.htm)计算 `unordered_multimap` 容器使用的哈希函数对象。 |
| 24 | [`unordered_multimap::insert()`](/cpp_standard_library/cpp_unordered_multimap_insert_val.htm) `值版本`通过在 `unordered_multimap` 中插入新元素来扩展容器。 |
| 25 | [`unordered_multimap::insert()`](/cpp_standard_library/cpp_unordered_multimap_insert_move.htm) `移动版本`通过插入新元素来扩展 `unordered_multimap`。 |
| 26 | [`unordered_multimap::insert()`](/cpp_standard_library/cpp_unordered_multimap_insert_hint.htm) `提示版本`通过在 `unordered_multimap` 中插入新元素来扩展容器。 |
| 27 | [`unordered_multimap::insert()`](/cpp_standard_library/cpp_unordered_multimap_insert_hint_move.htm) `提示移动版本`通过使用移动语义在 `unordered_multimap` 中插入新元素来扩展容器。 |
| 28 | [`unordered_multimap::insert()`](/cpp_standard_library/cpp_unordered_multimap_insert_range.htm) `范围版本`通过在 `unordered_multimap` 中插入新元素来扩展容器。 |
| 29 | [`unordered_multimap::insert()`](/cpp_standard_library/cpp_unordered_multimap_insert_initializer_list.htm) `初始化列表版本`通过从初始值设定项列表插入新元素来扩展 `unordered_multimap`。 |
| 30 | [`unordered_multimap::key_eq()`](/cpp_standard_library/cpp_unordered_multimap_key_eq.htm)返回比较键是否相等的函数。 |
| 31 | [`unordered_multimap::load_factor()`](/cpp_standard_library/cpp_unordered_multimap_load_factor.htm)返回 `unordered_multimap` 容器的当前负载因子。 |
| 32 | [`unordered_multimap::max_bucket_count()`](/cpp_standard_library/cpp_unordered_multimap_max_bucket_count.htm)返回 `unordered_multimap` 容器可以拥有的最大存储桶数。 |
| 33 | [`unordered_multimap::max_load_factor()`](/cpp_standard_library/cpp_unordered_multimap_max_load_factor_get.htm) `获取版本`返回 `unordered_multimap` 容器的当前最大负载因子。 |
| 34 | [`unordered_multimap::max_load_factor()`](/cpp_standard_library/cpp_unordered_multimap_max_load_factor_set.htm) `设置版本`为 `unordered_multimap` 容器分配新的负载因子。 |
| 35 | [`unordered_multimap::max_size()`](/cpp_standard_library/cpp_unordered_multimap_max_size.htm)返回 `unordered_multimap` 可以容纳的最大元素数。 |
| 36 | [`unordered_multimap::operator=()`](/cpp_standard_library/cpp_unordered_multimap_operator_assignment_copy.htm) `复制版本`通过替换旧内容将新内容分配给 `unordered_multimap`，并在必要时修改大小。 |
| 37 | [`unordered_multimap::operator=()`](/cpp_standard_library/cpp_unordered_multimap_operator_assignment_move.htm) `移动版本`将一个 `unordered_multimap` 的内容移动到另一个 `unordered_multimap` 中，并根据需要修改大小。 |
| 38 | [`unordered_multimap::operator=()`](/cpp_standard_library/cpp_unordered_multimap_operator_assignment_initializer_list.htm) `初始化列表版本`将元素从初始值设定项列表复制到 `unordered_multimap`。 |
| 39 | [`unordered_multimap::rehash()`](/cpp_standard_library/cpp_unordered_multimap_rehash.htm)将容器中的桶数设置为 `n` 或更多。 |
| 40 | [`unordered_multimap::reserve()`](/cpp_standard_library/cpp_unordered_multimap_reserve.htm)将容器中的桶数设置为最适合包含至少 `n` 个元素。 |
| 41 | [`unordered_multimap::size()`](/cpp_standard_library/cpp_unordered_multimap_size.htm)返回 `unordered_multimap` 中存在的元素数。 |
| 42 | [`unordered_multimap::swap()`](/cpp_standard_library/cpp_unordered_multimap_swap.htm)将第一个 `unordered_multimap` 的内容与另一个交换。 |

### 非成员重载函数

| 序号 | 方法及说明 |
| --- | --- |
| 1 | [`unordered_multimap::operator==()`](/cpp_standard_library/cpp_unordered_multimap_operator_equal_to.htm)测试两个 `unordered_multimap` 是否相等。 |
| 2 | [`unordered_multimap::operator!=()`](/cpp_standard_library/cpp_unordered_multimap_operator_not_equal_to.htm)测试两个 `unordered_multimap` 是否相等。 |
| 3 | [`unordered_multimap::swap()`](/cpp_standard_library/cpp_unordered_multimap_swap_unordered_multimap.htm)将第一个 `unordered_multimap` 的内容与另一个交换。 |