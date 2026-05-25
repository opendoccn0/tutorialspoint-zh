# C++ 库 - 队列

## 队列简介

队列是一种设计用于在 FIFO（先进先出）上下文中操作的数据结构。在队列中，元素从后端插入，从前端删除。

队列类是容器适配器。容器是保存相同类型数据的对象。队列可以从不同的序列容器创建。容器适配器不支持迭代器，因此我们不能使用它们进行数据操作。然而，它们分别支持用于数据插入和删除的`push()`和`pop()`成员函数。

## 定义

以下是 `<queue>` 头文件中 `std::queue` 的定义

```cpp
template <class T, class Container = deque<T> > class queue;
```

## 参数

*   `T` - 所包含元素的类型。
    `T` 可以替换为任何其他数据类型，包括用户定义的类型。
*   `Container` - 底层容器对象的类型。

## 成员类型

以下成员类型可以用作成员函数的参数或返回类型。

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | 值类型 | `T`（模板的第一个参数） |
| 2 | 容器类型 | 模板的第二个参数 |
| 3 | 尺寸类型 | `size_t` |
| 4 | 引用 | `值类型&` |
| 5 | 常量引用 | `const 值类型&` |
| 6 | 差异类型 | `ptrdiff_t` |

## `<queue>` 中的函数

下面是 `<queue>` 标头中所有方法的列表。

### 构造函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`queue::queue`](/cpp_standard_library/cpp_queue_default_constructor.htm) `默认构造函数` 构造一个空队列对象，包含零个元素。 |
| 2 | [`queue::queue`](/cpp_standard_library/cpp_queue_initialize_constructor.htm) `初始化构造函数` 构造一个队列对象并通过 `ctnr` 的副本分配内部容器。 |
| 3 | [`queue::queue`](/cpp_standard_library/cpp_queue_move_constructor.htm) `移动构造函数` 使用移动语义用 `other` 的内容构造队列。 |
| 4 | [`queue::queue`](/cpp_standard_library/cpp_queue_copy_constructor.htm) `复制构造函数` 使用现有队列 `other` 中存在的每个元素的副本构造一个队列。 |

### 析构函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`queue::~queue`](/cpp_standard_library/cpp_queue_destructor.htm) 通过释放容器内存来销毁队列。 |

### 成员函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`queue::back`](/cpp_standard_library/cpp_queue_back.htm) 返回对队列最后一个元素的引用。 |
| 2 | [`queue::emplace`](/cpp_standard_library/cpp_queue_emplace.htm) 构造新元素并将其插入到队列末尾。 |
| 3 | [`queue::empty`](/cpp_standard_library/cpp_queue_empty.htm) 测试队列是否为空。 |
| 4 | [`queue::front`](/cpp_standard_library/cpp_queue_front.htm) 返回对队列第一个元素的引用。 |
| 5 | [`queue::operator=`](/cpp_standard_library/cpp_queue_operator_assignment_copy.htm) `复制版本` 通过替换旧内容将新内容分配到队列。 |
| 6 | [`queue::operator=`](/cpp_standard_library/cpp_queue_operator_assignment_move.htm) `移动版本` 通过替换旧内容将新内容分配到队列。 |
| 7 | [`queue::pop`](/cpp_standard_library/cpp_queue_pop.htm) 删除队列的前面元素。 |
| 8 | [`queue::push`](/cpp_standard_library/cpp_queue_push_copy.htm) `副本版本` 在队列末尾插入新元素。 |
| 9 | [`queue::push`](/cpp_standard_library/cpp_queue_push_move.htm) `移动版本` 在队列末尾插入新元素。 |
| 10 | [`queue::size`](/cpp_standard_library/cpp_queue_size.htm) 返回队列中存在的元素总数。 |
| 11 | [`queue::swap`](/cpp_standard_library/cpp_queue_swap.htm) 将队列的内容与另一个队列的内容交换。 |

### 非成员重载函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`operator==`](/cpp_standard_library/cpp_queue_operator_equal_to.htm) 测试两个队列是否相等。 |
| 2 | [`operator!=`](/cpp_standard_library/cpp_queue_operator_not_equal_to.htm) 测试两个队列是否相等。 |
| 3 | [`operator<`](/cpp_standard_library/cpp_queue_operator_less_than.htm) 测试第一个队列是否小于其他队列。 |
| 4 | [`operator<=`](/cpp_standard_library/cpp_queue_operator_less_than_or_equal_to.htm) 测试第一个队列是否小于或等于其他队列。 |
| 5 | [`operator>`](/cpp_standard_library/cpp_queue_operator_greater_than.htm) 测试第一个队列是否大于其他队列。 |
| 6 | [`operator>=`](/cpp_standard_library/cpp_queue_operator_greater_than_or_equal_to.htm) 测试第一个队列是否大于或等于其他队列。 |
| 7 | [`swap`](/cpp_standard_library/cpp_queue_swap_queue.htm) 交换两个队列的内容。 |

## priority_queue 简介

优先级队列是保存优先级的队列数据结构。优先级队列类似于堆数据结构，其中元素可以按任何顺序插入，并且始终首先检索最大堆元素。

## 定义

以下是 `<queue>` 头文件中 `std::priority_queue` 的定义

```cpp
template <class T, class Container = vector<T>,
class Compare = less<typename Container::value_type> > class priority_queue;
```

## 参数

*   `T` - 所包含元素的类型。
    `T` 可以替换为任何其他数据类型，包括用户定义的类型。
*   `Container` - 底层容器对象的类型。
*   `Compare` - 用于排序 `priority_queue` 的比较对象。
    这可能是可以比较其两个参数的函数指针或函数对象。

## 成员类型

以下成员类型可以用作成员函数的参数或返回类型。

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | 值类型 | `T`（模板的第一个参数） |
| 2 | 容器类型 | 模板的第二个参数 |
| 3 | 尺寸类型 | `size_t` |
| 4 | 引用 | `值类型&` |
| 5 | 常量引用 | `const 值类型&` |
| 6 | 差异类型 | `ptrdiff_t` |

## `<queue>` 中的函数

下面是 `<queue>` 标头中所有方法的列表。

### 构造函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`priority_queue::priority_queue`](/cpp_standard_library/cpp_priority_queue_default_constructor.htm) `默认构造函数` 构造一个空的 `priority_queue`，元素为零。 |
| 2 | [`priority_queue::priority_queue`](/cpp_standard_library/cpp_priority_queue_initialize_constructor.htm) `初始化构造函数` 构造一个 `priority_queue` 对象并通过 `ctnr` 的副本分配内部容器。 |
| 3 | [`priority_queue::priority_queue`](/cpp_standard_library/cpp_priority_queue_range_constructor.htm) `范围构造函数` 构造一个 `priority_queue`，其中包含从 `first` 到 `last` 范围内的尽可能多的元素。 |
| 4 | [`priority_queue::priority_queue`](/cpp_standard_library/cpp_priority_queue_move_constructor.htm) `移动构造函数` 使用移动语义用 `other` 的内容构造 `priority_queue`。 |
| 5 | [`priority_queue::priority_queue`](/cpp_standard_library/cpp_priority_queue_copy_constructor.htm) `复制构造函数` 使用现有优先级队列中存在的每个元素的副本构造一个优先级队列。 |

### 析构函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`priority_queue::~priority_queue`](/cpp_standard_library/cpp_priority_queue_destructor.htm) 通过释放容器内存来销毁 `priority_queue`。 |

### 成员函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`priority_queue::emplace`](/cpp_standard_library/cpp_priority_queue_emplace.htm) 构造新元素并将其按排序顺序插入到 `priority_queue` 中。 |
| 2 | [`priority_queue::empty`](/cpp_standard_library/cpp_priority_queue_empty.htm) 测试 `priority_queue` 是否为空。 |
| 3 | [`priority_queue::operator=`](/cpp_standard_library/cpp_priority_queue_operator_assignment_copy.htm) `复制版本` 通过替换旧内容将新内容分配给 `priority_queue`。 |
| 4 | [`priority_queue::operator=`](/cpp_standard_library/cpp_priority_queue_operator_assignment_move.htm) `移动版本` 通过替换旧内容将新内容分配给 `priority_queue`。 |
| 5 | [`priority_queue::pop`](/cpp_standard_library/cpp_priority_queue_pop.htm) 删除 `priority_queue` 的前面元素。 |
| 6 | [`priority_queue::push`](/cpp_standard_library/cpp_priority_queue_push_copy.htm) `复制版本` 按排序顺序插入新元素。 |
| 7 | [`priority_queue::push`](/cpp_standard_library/cpp_priority_queue_push_move.htm) `移动版本` 按排序顺序插入新元素。 |
| 8 | [`priority_queue::size`](/cpp_standard_library/cpp_priority_queue_size.htm) 返回 `priority_queue` 中存在的元素总数。 |
| 9 | [`priority_queue::swap`](/cpp_standard_library/cpp_priority_queue_swap.htm) 将 `priority_queue` 的内容与另一个 `priority_queue` 的内容交换。 |
| 10 | [`priority_queue::top`](/cpp_standard_library/cpp_priority_queue_top.htm) 返回对 `priority_queue` 第一个元素的引用。 |

### 非成员重载函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`swap`](/cpp_standard_library/cpp_priority_queue_swap_priority_queue.htm) 将 `priority_queue` 的内容与另一个 `priority_queue` 的内容交换。 |