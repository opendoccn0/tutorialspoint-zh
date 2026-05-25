# C++ 库 - <迭代器>

## 介绍

它是一个类似指针的对象，可以使用 `++` 递增，使用 `*` 取消引用，并使用 `!=` 与另一个迭代器进行比较。

## 类别

| 类别 | 特性 | 有效的表达式 |
| :--- | :--- | :--- |
| 所有类别 | `可复制构造`、`可复制分配`和`可破坏` | `X b(a);` `b = a;` |
| 可以递增 | | `++a` `a++` |
| 随机访问 | 双向 | 向前 | 输入 | 它支持相等/不等比较 | `a == b` `a != b` |
| | | | | 它可以作为`右值取消引用` | `*a` `a->m` |
| 输出 | | | | 它可以作为`左值取消引用`（仅适用于`可变迭代器类型`） | `*a = t` `*a++ = t` |
| | `默认可构造` | `X a;` `X()` |
| | 多次传递：解引用或递增都不影响解引用性 | `{ b = a; *a++; *b; }` |
| | 可以递减 | `--a` `a--` `*a--` |
| | 它支持算术运算符 `+` 和 `-` | `a+n` `n+a` `a-b` |
| | 它支持迭代器之间的不等式比较（`<`、`>`、`<=`和`>=`） | `a < b` `a > b` `a <= b` `a >= b` |
| | 它支持复合赋值操作 `+=` 和 `-=` | `a+=n` `a-=n` |
| | 它支持偏移解引用运算符（`[]`） | `a[n]` |

## 功能

| 序号 | 功能及说明 |
| :--- | :--- |
| 1 | [`advance`](/cpp_standard_library/cpp_iterator_advance.htm) 它将迭代器 `it` 推进了 `n` 个元素位置。 |
| 2 | [`distance`](/cpp_standard_library/cpp_iterator_distance.htm) 它返回迭代器之间的距离。 |
| 3 | [`begin`](/cpp_standard_library/cpp_iterator_begin.htm) 它用于开始迭代器。 |
| 4 | [`end`](/cpp_standard_library/cpp_iterator_end.htm) 它用于结束迭代器。 |
| 5 | [`prev`](/cpp_standard_library/cpp_iterator_prev.htm) 它用于获取前一个元素的迭代器。 |
| 6 | [`next`](/cpp_standard_library/cpp_iterator_next.htm) 它用于获取下一个元素的迭代器。 |

## 迭代器生成器

| 序号 | 迭代器生成器和描述 |
| :--- | :--- |
| 1 | [`back_inserter`](/cpp_standard_library/cpp_iterator_back_inserter.htm) 它构造后插入迭代器。 |
| 2 | [`inserter`](/cpp_standard_library/cpp_iterator_inserter.htm) 它构造插入迭代器。 |
| 3 | [`make_move_iterator`](/cpp_standard_library/cpp_iterator_make_move_iterator.htm) 它构造移动迭代器。 |

## 课程

| 序号 | 类别和描述 |
| :--- | :--- |
| 1 | [`iterator`](/cpp_standard_library/cpp_iterator_iterator.htm) 它是迭代器基类。 |
| 2 | [`iterator_traits`](/cpp_standard_library/cpp_iterator_iterator_traits.htm) 它是一个迭代器特性。 |

## 预定义迭代器

| 序号 | 预定义迭代器和描述 |
| :--- | :--- |
| 1 | [`reverse_iterator`](/cpp_standard_library/cpp_iterator_reverse_iterator.htm) 它是一个反向迭代器。 |
| 2 | [`move_iterator`](/cpp_standard_library/cpp_iterator_move_iterator.htm) 它是一个移动迭代器。 |
| 3 | [`back_insert_iterator`](/cpp_standard_library/cpp_iterator_back_insert_iterator.htm) 它是一个后插入迭代器。 |
| 4 | [`front_insert_iterator`](/cpp_standard_library/cpp_iterator_front_insert_iterator.htm) 它是一个前插入迭代器。 |
| 5 | [`insert_iterator`](/cpp_standard_library/cpp_iterator_insert_iterator.htm) 它用于插入迭代器。 |
| 6 | [`istream_iterator`](/cpp_standard_library/cpp_iterator_istream_iterator.htm) 它是一个输入流迭代器。 |
| 7 | [`ostream_iterator`](/cpp_standard_library/cpp_iterator_ostream_iterator.htm) 它是一个输出流迭代器。 |
| 8 | [`istreambuf_iterator`](/cpp_standard_library/cpp_iterator_istreambuf_iterator.htm) 它是一个输入流缓冲区迭代器。 |
| 9 | [`ostreambuf_iterator`](/cpp_standard_library/cpp_iterator_ostreambuf_iterator.htm) 它是一个输出流缓冲区迭代器。 |

## 类别标签

| 序号 | 类别标签和描述 |
| :--- | :--- |
| 1 | [`input_iterator_tag`](/cpp_standard_library/cpp_iterator_input_iterator_tag.htm) 输入迭代器类别。 |
| 2 | [`output_iterator_tag`](/cpp_standard_library/cpp_iterator_output_iterator_tag.htm) 输出迭代器类别。 |
| 3 | [`forward_iterator_tag`](/cpp_standard_library/cpp_iterator_forward_iterator_tag.htm) 前向迭代器类别。 |
| 4 | [`bidirectional_iterator_tag`](/cpp_standard_library/cpp_iterator_bidirectional_iterator_tag.htm) 双向迭代器类别。 |
| 5 | [`random_access_iterator_tag`](/cpp_standard_library/cpp_iterator_random_access_iterator_tag.htm) 随机访问迭代器类别。 |