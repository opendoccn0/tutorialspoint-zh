# C++ 库 - <地图>

## 地图介绍

Map是类似字典的数据结构。它是一个（键，值）对序列，其中每个唯一键仅与单个值相关联。它通常被称为`关联数组`。

在映射中，键值通常用于对元素进行排序。对于映射数据类型，键和值可以不同，表示为

```
typedef pair<const Key, T> value_type;
```

映射通常以二叉搜索树的形式实现。

零尺寸的地图也是有效的。在这种情况下，`map.begin()` 和 `map.end()` 指向同一位置。

## 定义

以下是 `<map>` 头文件中 `std::map` 的定义

```
template < class Key,
           class T,
           class Compare = less<Key>,
           class Alloc = allocator<pair<const Key,T> >
           > class map;
```

## 参数

*   `Key` - 密钥的类型。
*   `T` - 映射值的类型。
*   `比较`- 一个二元谓词，将两个元素键作为参数并返回一个布尔值。
*   `Alloc` - 分配器对象的类型。

`T` 可以替换为任何其他数据类型，包括用户定义的类型。

## 会员类型

以下成员类型可以用作成员函数的参数或返回类型。

| 先生。 | 会员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | 密钥类型 | `Key`（模板的第一个参数） |
| 2 | 映射类型 | `T`（模板的第二个参数） |
| 3 | 关键比较 | `比较`（模板的第三个参数） |
| 4 | 分配器类型 | `Alloc`（模板的第四个参数） |
| 5 | 值类型 | `对<const key_type,mapped_type>` |
| 6 | 值比较 | 用于比较元素的嵌套函数类 |
| 7 | 参考 | `分配器类型::引用` |
| 8 | 常量引用 | `分配器类型::const_reference` |
| 9 | 指针 | `分配器_类型::指针` |
| 10 | 常量指针 | `分配器类型::常量指针` |
| 11 | 迭代器 | `value_type`的双向迭代器 |
| 12 | 常量迭代器 | `const value_type`的双向迭代器 |
| 13 | 反向迭代器 | 反向迭代器 |
| 14 | 常量反向迭代器 | 常数反向迭代器 |
| 15 | 差异类型 | `ptrdiff_t` |
| 16 | 尺码类型 | `尺寸_t` |

## <map> 中的函数

下面是 `<map>` 标头中所有方法的列表。

### 构造函数

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | [`map::map`](/cpp_standard_library/cpp_map_default_constructor.htm) `默认构造函数`构造一个具有零个元素的空映射。 |
| 2 | [`map::map`](/cpp_standard_library/cpp_map_range_constructor.htm) `范围构造函数`构造一个包含与`第一个`到`最后`一个范围内尽可能多的元素的映射。 |
| 3 | [`map::map`](/cpp_standard_library/cpp_multimap_copy_costructor.htm) `复制构造函数`使用现有地图中存在的每个元素的副本构造地图。 |
| 4 | [`map::map`](/cpp_standard_library/cpp_multimap_move_costructor.htm) `移动构造函数`使用移动语义构造具有其他内容的地图。 |
| 5 | [`map::map`](/cpp_standard_library/cpp_map_initializer_list_constructor.htm) `初始值设定项列表构造函数`从初始化列表构造一个映射。 |

### 析构函数

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | [`地图::~地图`](/cpp_standard_library/cpp_map_destructor.htm)通过释放内存来销毁地图对象。 |

### 会员功能

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | [`地图::在`](/cpp_standard_library/cpp_map_at.htm)返回对与键`k`关联的映射值的引用。 |
| 2 | [`地图::开始`](/cpp_standard_library/cpp_map_begin.htm)返回一个引用映射的第一个元素的迭代器。 |
| 3 | [`地图::cbegin`](/cpp_standard_library/cpp_map_cbegin.htm)返回一个常量迭代器，它引用映射的第一个元素。 |
| 4 | [`地图::cend`](/cpp_standard_library/cpp_map_cend.htm)返回一个常量迭代器，它指向映射的`末尾`元素。 |
| 5 | [`地图::清晰`](/cpp_standard_library/cpp_map_clear.htm)通过删除所有元素来销毁地图并将地图大小设置为零。 |
| 6 | [`地图::计数`](/cpp_standard_library/cpp_map_count.htm)返回与键`k`关联的映射值的数量。 |
| 7 | [`地图::crbegin`](/cpp_standard_library/cpp_map_crbegin.htm)返回一个常量反向迭代器，它指向容器 i 的最后一个元素。 |
| 8 | [`地图::crend`](/cpp_standard_library/cpp_map_crend.htm)返回一个常量反向迭代器，它指向容器 i 中第一个元素之前的理论元素。 |
| 9 | [`地图::安放`](/cpp_standard_library/cpp_map_emplace.htm)通过插入新元素来扩展容器。 |
| 10 | [`map::emplace_hint`](/cpp_standard_library/cpp_map_emplace_hint.htm) `提示版本`使用提示作为元素位置在映射中插入新元素。 |
| 11 | [`地图::空`](/cpp_standard_library/cpp_map_empty.htm)测试地图是否为空。 |
| 12 | [`地图::结束`](/cpp_standard_library/cpp_map_end.htm)返回一个指向映射中`末尾元素的迭代器。` |
| 13 | [`地图::相等范围`](/cpp_standard_library/cpp_map_equal_range.htm)返回与特定键匹配的元素范围。 |
| 14 | [`地图::擦除`](/cpp_standard_library/cpp_map_erase_position.htm) `位置版本`从位置`移除地图的单个元素。 |
| 15 | [`地图::擦除`](/cpp_standard_library/cpp_map_erase_position_v2.htm) `位置版本`从位置`移除地图的单个元素。 |
| 16 | [`地图::擦除`](/cpp_standard_library/cpp_map_erase_key.htm) `键`删除与键`k`关联的映射值。 |
| 17 | [`地图::擦除`](/cpp_standard_library/cpp_map_erase_range.htm) `范围版本`从地图中删除元素范围。 |
| 18 | [`地图::擦除`](/cpp_standard_library/cpp_map_erase_range_v2.htm) `范围版本`从地图中删除元素范围。 |
| 19 | [`地图::查找`](/cpp_standard_library/cpp_map_find.htm)查找与键`k`关联的元素。 |
| 20 | [`地图::获取分配器`](/cpp_standard_library/cpp_map_get_allocator.htm)返回与映射关联的分配器。 |
| 21 | [`map::插入`](/cpp_standard_library/cpp_map_insert_single_element.htm) `单个元素`通过在映射中插入新元素来扩展容器。 |
| 22 | [`地图::插入`](/cpp_standard_library/cpp_map_insert_hint.htm) `提示版本`通过在映射中插入新元素来扩展容器。 |
| 23 | [`地图::插入`](/cpp_standard_library/cpp_map_insert_range.htm) `范围版本`通过在地图中插入新元素来扩展容器。 |
| 24 | [`地图::插入`](/cpp_standard_library/cpp_map_insert_hint_move.htm) `移动提示版本`通过插入新元素来扩展映射。 |
| 25 | [`map::插入`](/cpp_standard_library/cpp_map_insert_initializer_list.htm) `初始化列表版本`通过从初始值设定项列表插入新元素来扩展映射。 |
| 26 | [`地图::key_comp`](/cpp_standard_library/cpp_map_key_comp.htm)返回一个比较键的函数对象，它是此容器的构造函数参数`comp`的副本。 |
| 27 | [`地图::下界`](/cpp_standard_library/cpp_map_lower_bound.htm)返回一个迭代器，指向第一个不小于键`k`的元素。 |
| 28 | [`地图::最大尺寸`](/cpp_standard_library/cpp_map_max_size.htm)返回映射可以容纳的最大元素数。 |
| 29 | [`地图::运算符=`](/cpp_standard_library/cpp_map_operator_assignment_copy.htm) `复制版本`通过替换旧内容来将新内容分配给地图，并在必要时修改大小。 |
| 30 | [`map::operator=`](/cpp_standard_library/cpp_map_operator_assignment_move.htm) `移动版本`将一张地图的内容移动到另一张地图中，并根据需要修改大小。 |
| 31 | [`map::operator=`](/cpp_standard_library/cpp_map_operator_assignment_initializer_list.htm) `初始化列表版本`将元素从初始值设定项列表复制到映射。 |
| 32 | [`map::operator[]`](/cpp_standard_library/cpp_map_operator_subscript_copy.htm) `复制版本`如果键`k`与容器中的元素匹配，则方法返回对该元素的引用。 |
| 33 | [`map::operator[]`](/cpp_standard_library/cpp_map_operator_subscript_move.htm) `移动版本`如果键`k`与容器中的元素匹配，则方法返回对该元素的引用。 |
| 34 | [`地图::r开始`](/cpp_standard_library/cpp_map_rbegin.htm)返回一个反向迭代器，它指向映射的最后一个元素。 |
| 35 | [`地图::撕裂`](/cpp_standard_library/cpp_map_rend.htm)返回一个反向迭代器，它指向映射 i 的反向端。 |
| 36 | [`地图::大小`](/cpp_standard_library/cpp_map_size.htm)返回地图中存在的元素数量。 |
| 37 | [`地图::交换`](/cpp_standard_library/cpp_map_swap.htm)将`map`的内容与`map x`的内容交换。 |
| 38 | [`地图::上限`](/cpp_standard_library/cpp_map_upper_bound.htm)返回一个指向第一个大于键`k`的元素的迭代器。 |
| 39 | [`地图::value_comp`](/cpp_standard_library/cpp_map_value_comp.htm)返回一个比较`std::map::value_type`类型的对象的函数对象。 |

### 非成员重载函数

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | [`运算符==`](/cpp_standard_library/cpp_map_operator_equal_to.htm)测试两个映射是否相等。 |
| 2 | [`运算符！=`](/cpp_standard_library/cpp_map_operator_not_equal_to.htm)测试两个映射是否相等。 |
| 3 | [`运算符<`](/cpp_standard_library/cpp_map_operator_less_than.htm)测试第一个地图是否小于其他地图。 |
| 4 | [`地图::运算符<=`](/cpp_standard_library/cpp_map_operator_less_than_or_equal_to.htm)测试第一个地图是否小于或等于其他地图。 |
| 5 | [`运算符>`](/cpp_standard_library/cpp_map_operator_greater_than.htm)测试第一个地图是否大于其他地图。 |
| 6 | [`运算符>=`](/cpp_standard_library/cpp_map_operator_greater_than_or_equal_to.htm)测试第一个地图是否大于或等于其他地图。 |
| 7 | [`交换（）`](/cpp_standard_library/cpp_map_swap_map.htm)将`map`的内容与`map x`的内容交换。 |

## 多图简介

Multimap 是类似字典的数据结构。它是一个`（键，值）`对序列，其中多个值可以与等效键关联。它通常被称为`关联数组`。

在多重映射中，键值通常用于对元素进行排序。对于多重映射，键和值的数据类型可以不同，表示为

```
typedef pair<const Key, T> value_type;
```

多重映射通常被实现为二叉搜索树。

零大小的多重贴图也是有效的。在这种情况下，`multimap.begin()` 和 `multimap.end()` 指向同一位置。

## 定义

以下是 `<multimap>` 头文件中 `std::multimap` 的定义

```
template < class Key,
           class T,
           class Compare = less<Key>,
           class Alloc = allocator<pair<const Key,T> >
           > class multimap;
```

## 参数

*   `Key` - 密钥的类型。
*   `T` - 映射值的类型。
*   `比较`- 一个二元谓词，将两个元素键作为参数并返回一个布尔值。
*   `Alloc` - 分配器对象的类型。

`T` 可以替换为任何其他数据类型，包括用户定义的类型。

## 会员类型

以下成员类型可以用作成员函数的参数或返回类型。

| 先生。 | 会员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | 密钥类型 | `Key`（模板的第一个参数） |
| 2 | 映射类型 | `T`（模板的第二个参数） |
| 3 | 关键比较 | `比较`（模板的第三个参数） |
| 4 | 分配器类型 | `Alloc`（模板的第四个参数） |
| 5 | 值类型 | `对<const key_type,mapped_type>` |
| 6 | 值比较 | 用于比较元素的嵌套函数类 |
| 7 | 参考 | `分配器类型::引用` |
| 8 | 常量引用 | `分配器类型::const_reference` |
| 9 | 指针 | `分配器_类型::指针` |
| 10 | 常量指针 | `分配器类型::常量指针` |
| 11 | 迭代器 | `value_type`的双向迭代器 |
| 12 | 常量迭代器 | `const value_type`的双向迭代器 |
| 13 | 反向迭代器 | 反向迭代器 |
| 14 | 常量反向迭代器 | 常数反向迭代器 |
| 15 | 差异类型 | `ptrdiff_t` |
| 16 | 尺码类型 | `尺寸_t` |

## 来自 <multimap> 的函数

下面是 `<multimap>` 标头中所有方法的列表。

### 构造函数

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | [`multimap::multimap`](/cpp_standard_library/cpp_multimap_default_constructor.htm) `默认构造函数`构造一个具有零个元素的空多重映射。 |
| 2 | [`multimap::multimap`](/cpp_standard_library/cpp_multimap_range_constructor.htm) `范围构造函数`构造一个多重映射，其元素数量与`第一个`到`最后`一个范围内的元素数量相同。 |
| 3 | [`multimap::multimap`](/cpp_standard_library/cpp_multimap_copy_costructor.htm) `复制构造函数`使用现有多重映射中存在的每个元素的副本构造多重映射。 |
| 4 | [`multimap::multimap`](/cpp_standard_library/cpp_multimap_move_costructor.htm) `移动构造函数`使用移动语义使用其他内容构造多重映射。 |
| 5 | [`multimap::multimap`](/cpp_standard_library/cpp_multimap_initializer_list_constructor.htm) `初始值设定项列表构造函数`从初始化列表构造多重映射。 |

### 析构函数

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | [`多重映射::~多重映射`](/cpp_standard_library/cpp_multimap_destructor.htm)通过释放内存来销毁多重映射对象。 |

### 会员功能

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`multimap::begin()`](/cpp_standard_library/cpp_multimap_begin.htm) 返回一个引用多重映射的第一个元素的迭代器。 |
| 2 | [`multimap::cbegin()`](/cpp_standard_library/cpp_multimap_cbegin.htm) 返回一个常量迭代器，它引用多重映射的第一个元素。 |
| 3 | [`multimap::cend()`](/cpp_standard_library/cpp_multimap_cend.htm) 返回一个常量迭代器，它指向多重映射的末尾元素。 |
| 4 | [`multimap::clear()`](/cpp_standard_library/cpp_multimap_clear.htm) 通过删除所有元素来销毁多重映射并将多重映射的大小设置为零。 |
| 5 | [`multimap::count(k)`](/cpp_standard_library/cpp_multimap_count.htm) 返回与键`k`关联的多重映射值的数量。 |
| 6 | [`multimap::crbegin()`](/cpp_standard_library/cpp_multimap_crbegin.htm) 返回一个常量反向迭代器，它指向容器的最后一个元素。 |
| 7 | [`multimap::crend()`](/cpp_standard_library/cpp_multimap_crend.htm) 返回一个常量反向迭代器，该迭代器指向容器中第一个元素之前的理论元素。 |
| 8 | [`multimap::emplace()`](/cpp_standard_library/cpp_multimap_emplace.htm) 通过插入新元素来扩展容器。 |
| 9 | [`multimap::emplace_hint()`](/cpp_standard_library/cpp_multimap_empace_hint.htm) 提示版本，使用提示作为元素位置在多重映射中插入新元素。 |
| 10 | [`multimap::empty()`](/cpp_standard_library/cpp_multimap_empty.htm) 测试多重映射是否为空。 |
| 11 | [`multimap::end()`](/cpp_standard_library/cpp_multimap_end.htm) 返回一个迭代器，该迭代器指向多重映射中的末尾元素。 |
| 12 | [`multimap::equal_range()`](/cpp_standard_library/cpp_multimap_equal_range.htm) 返回与特定键匹配的元素范围。 |
| 13 | [`multimap::erase(position)`](/cpp_standard_library/cpp_multimap_erase_position.htm) 位置版本，从位置移除多重映射的单个元素。 |
| 14 | [`multimap::erase(position)`](/cpp_standard_library/cpp_multimap_erase_position_v2.htm) 位置版本，从位置移除多重映射的单个元素。 |
| 15 | [`multimap::erase(k)`](/cpp_standard_library/cpp_multimap_erase_key.htm) 键版本，删除与键`k`关联的映射值。 |
| 16 | [`multimap::erase(first, last)`](/cpp_standard_library/cpp_multimap_erase_range.htm) 范围版本，从多重映射中删除元素范围。 |
| 17 | [`multimap::erase(first, last)`](/cpp_standard_library/cpp_multimap_erase_range_v2.htm) 范围版本，从多重映射中删除元素范围。 |
| 18 | [`multimap::find(k)`](/cpp_standard_library/cpp_multimap_find.htm) 查找与键`k`关联的元素。 |
| 19 | [`multimap::get_allocator()`](/cpp_standard_library/cpp_mutimap_get_allocator.htm) 返回与多重映射关联的分配器。 |
| 20 | [`multimap::insert(elem)`](/cpp_standard_library/cpp_mulitmap_insert_single_element.htm) 单个元素版本，通过在多重映射中插入新元素来扩展容器。 |
| 21 | [`multimap::insert(hint, elem)`](/cpp_standard_library/cpp_multimap_insert_hint.htm) 提示版本，通过在多重映射中插入新元素来扩展容器。 |
| 22 | [`multimap::insert(range)`](/cpp_standard_library/cpp_multimap_insert_range.htm) 范围版本，通过在多重映射中插入新元素来扩展容器。 |
| 23 | [`multimap::insert(hint, elem)`](/cpp_standard_library/cpp_multimap_insert_hint_move.htm) 移动提示版本，通过插入新元素来扩展多重映射。 |
| 24 | [`multimap::insert(init_list)`](/cpp_standard_library/cpp_multimap_insert_initializer_list.htm) 初始化列表版本，通过从初始值设定项列表插入新元素来扩展 multimap。 |
| 25 | [`multimap::key_comp()`](/cpp_standard_library/cpp_multimap_key_comp.htm) 返回一个比较键的函数对象，它是此容器的构造函数参数`comp`的副本。 |
| 26 | [`multimap::lower_bound(k)`](/cpp_standard_library/cpp_multimap_lower_bound.htm) 返回一个迭代器，指向第一个不小于键`k`的元素。 |
| 27 | [`multimap::max_size()`](/cpp_standard_library/cpp_multimap_max_size.htm) 返回 multimap 可以容纳的最大元素数。 |
| 28 | [`multimap::operator=(const& multimap)`](/cpp_standard_library/cpp_multimap_operator_assignment_copy.htm) 复制版本，通过替换旧内容将新内容分配给多重贴图，并根据需要修改大小。 |
| 29 | [`multimap::operator=(multimap&&)`](/cpp_standard_library/cpp_multimap_operator_assignment_move.htm) 移动版本，将一个多重贴图的内容移至另一多重贴图，并根据需要修改大小。 |
| 30 | [`multimap::operator=(initializer_list)`](/cpp_standard_library/cpp_multimap_operator_assignment_initializer_list.htm) 初始化列表版本，将元素从初始值设定项列表复制到多重映射。 |
| 31 | [`multimap::rbegin()`](/cpp_standard_library/cpp_multimap_rbegin.htm) 返回指向多重映射的最后一个元素的反向迭代器。 |
| 32 | [`multimap::rend()`](/cpp_standard_library/cpp_multimap_rend.htm) 返回一个反向迭代器，该迭代器指向多重映射的反向端。 |
| 33 | [`multimap::size()`](/cpp_standard_library/cpp_multimap_size.htm) 返回多重映射中存在的元素数。 |
| 34 | [`multimap::swap(multimap&)`](/cpp_standard_library/cpp_multimap_swap.htm) 将 multimap 的内容与 multimap x 的内容交换。 |
| 35 | [`multimap::upper_bound(k)`](/cpp_standard_library/cpp_multimap_upper_bound.htm) 返回一个指向第一个大于键`k`的元素的迭代器。 |
| 36 | [`multimap::value_comp()`](/cpp_standard_library/cpp_multimap_value_comp.htm) 返回一个比较`std::multimap::value_type`类型的对象的函数对象。 |

### 非成员重载函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`operator==(multimap&, multimap&)`](/cpp_standard_library/cpp_multimap_operator_equal_to.htm) 测试两个多重贴图是否相等。 |
| 2 | [`operator!=(multimap&, multimap&)`](/cpp_standard_library/cpp_multimap_operator_not_equal_to.htm) 测试两个多重贴图是否相等。 |
| 3 | [`operator<(multimap&, multimap&)`](/cpp_standard_library/cpp_multimap_operator_less_than.htm) 测试第一个多重贴图是否小于其他多重贴图。 |
| 4 | [`operator<=(multimap&, multimap&)`](/cpp_standard_library/cpp_multimap_less_than_or_equal_to.htm) 测试第一个多重贴图是否小于或等于其他多重贴图。 |
| 5 | [`operator>(multimap&, multimap&)`](/cpp_standard_library/cpp_multimap_operator_greater_than.htm) 测试第一个多重贴图是否大于其他多重贴图。 |
| 6 | [`operator>=(multimap&, multimap&)`](/cpp_standard_library/cpp_multimap_operator_greater_than_or_equal_to.htm) 测试第一个多重贴图是否大于或等于其他多重贴图。 |
| 7 | [`swap(multimap&, multimap&)`](/cpp_standard_library/cpp_multimap_swap_multimap.htm) 将 multimap 的内容与 multimap x 的内容交换。 |