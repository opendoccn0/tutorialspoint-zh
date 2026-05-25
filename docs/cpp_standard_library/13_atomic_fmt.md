# C++ 库 -

## 介绍

这些类型封装了一个值，其访问保证不会导致数据争用，并且可用于同步不同线程之间的内存访问。Atomics库提供了细粒度原子操作的组件，允许无锁并发编程。每个原子操作对于涉及同一对象的任何其他原子操作都是不可分割的。

### Atomics型

| 序号 | 会员类型及定义 |
| :--- | :--- |
| 1 | [`Atomics`](/cpp_standard_library/cpp_atomic.htm) 类模板以及 `bool`、整型和指针类型的特化 |

### C 风格Atomics类型

以下是原子类型，也在该标头中定义。

| 包含型 | Atomics型 | 描述 |
| :--- | :--- | :--- |
| `bool` | `atomic_bool` |  |
| `char` | `atomic_char` | *基本整数类型*的原子。这些是相应的完全专业化的类型定义 `atomic` 类模板或此类专业的基类。 |
| `signed char` | `atomic_schar` |  |
| `unsigned char` | `atomic_uchar` |  |
| `short` | `atomic_short` |  |
| `unsigned short` | `atomic_ushort` |  |
| `int` | `atomic_int` |  |
| `unsigned int` | `atomic_uint` |  |
| `long` | `atomic_long` |  |
| `unsigned long` | `atomic_ulong` |  |
| `long long` | `atomic_llong` |  |
| `unsigned long long` | `atomic_ullong` |  |
| `wchar_t` | `atomic_wchar_t` |  |
| `char16_t` | `atomic_char16_t` |  |
| `char32_t` | `atomic_char32_t` |  |
| `intmax_t` | `atomic_intmax_t` | *基于宽度的整数的*原子（那些定义在 `<cinttypes>`）。其中每一个都是上述基本整型原子之一的别名，或者是该类型的完全特化 `atomic` 类模板。 |
| `uintmax_t` | `atomic_uintmax_t` |  |
| `int_leastN_t` | `atomic_int_leastN_t` | 其中*N*是 8、16、32、64 或库支持的任何其他类型宽度中的一。 |
| `uint_leastN_t` | `atomic_uint_leastN_t` |  |
| `int_fastN_t` | `atomic_int_fastN_t` |  |
| `uint_fastN_t` | `atomic_uint_fastN_t` |  |
| `intptr_t` | `atomic_intptr_t` |  |
| `uintptr_t` | `atomic_uintptr_t` |  |
| `size_t` | `atomic_size_t` |  |
| `ptrdiff_t` | `atomic_ptrdiff_t` |  |

### Atomics类型的操作

| 序号 | 操作与定义 |
| :--- | :--- |
| 1 | [`atomic_is_lock_free`](/cpp_standard_library/cpp_atomic_is_lock_free.htm) 它用于检查原子类型的操作是否是无锁的 |
| 2 | [`atomic_store` 和 `atomic_store_explicit`](/cpp_standard_library/cpp_atomic_store.htm) 它自动用非原子参数替换原子对象的值 |
| 3 | [`atomic_load` 和 `atomic_load_explicit`](/cpp_standard_library/cpp_atomic_load.htm) 它以原子方式获取存储在原子对象中的值 |
| 4 | [`atomic_exchange` 和 `atomic_exchange_explicit`](/cpp_standard_library/cpp_atomic_exchange.htm) 它以原子方式用非原子参数替换原子对象的值，并返回原子对象的旧值 |
| 5 | [`atomic_compare_exchange_weak`、`atomic_compare_exchange_weak_explicit`、`atomic_compare_exchange_strong` 和 `atomic_compare_exchange_strong_explicit`](/cpp_standard_library/cpp_atomic_compare_exchange.htm) 它以原子方式将原子对象的值与非原子参数进行比较，如果相等则执行原子交换，如果不相等则执行原子加载 |
| 6 | [`atomic_fetch_add` 和 `atomic_fetch_add_explicit`](/cpp_standard_library/cpp_atomic_fetch_add.htm) 它将非原子值添加到原子对象并获取原子对象的先前值 |
| 7 | [`atomic_fetch_sub` 和 `atomic_fetch_sub_explicit`](/cpp_standard_library/cpp_atomic_fetch_sub.htm) 它从原子对象中减去非原子值并获得该原子的先前值 |
| 8 | [`atomic_fetch_and` 和 `atomic_fetch_and_explicit`](/cpp_standard_library/cpp_atomic_fetch_and.htm) 它将原子对象替换为与非原子参数进行逻辑与的结果，并获取原子对象的先前值 |
| 9 | [`atomic_fetch_or` 和 `atomic_fetch_or_explicit`](/cpp_standard_library/cpp_atomic_fetch_or.htm) 它将原子对象替换为与非原子参数进行逻辑或的结果，并获取原子对象的先前值 |
| 10 | [`atomic_fetch_xor` 和 `atomic_fetch_xor_explicit`](/cpp_standard_library/cpp_atomic_fetch_xor.htm) 它将原子对象替换为与非原子参数进行逻辑异或的结果，并获得原子对象的先前值 |

### 标志类型和操作

| 序号 | 标志类型及定义 |
| :--- | :--- |
| 1 | [`atomic_flag`](/cpp_standard_library/cpp_atomic_flag.htm) 无锁布尔原子类型 |
| 2 | [`atomic_flag_test_and_set` 和 `atomic_flag_test_and_set_explicit`](/cpp_standard_library/cpp_atomic_flag_test_and_set.htm) 它以原子方式将标志设置为 `true` 并返回其先前的值 |
| 3 | [`atomic_flag_clear` 和 `atomic_flag_clear_explicit`](/cpp_standard_library/cpp_atomic_flag_clear.htm) 它自动将标志的值设置为 `false` |