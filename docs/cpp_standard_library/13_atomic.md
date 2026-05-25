# C++ 库 -

* * *

## 介绍

这些类型封装了一个值，其访问保证不会导致数据争用，并且可用于同步不同线程之间的内存访问，并且Atomics库提供了细粒度Atomics操作的组件，允许无锁并发编程。每个Atomics操作对于涉及同一对象的任何其他Atomics操作都是不可分割的。

### Atomics型

| 先生。 | 会员类型及定义 |
| 1 | [Atomics](/cpp_standard_library/cpp_atomic.htm)Atomics类模板以及 bool、整型和指针类型的特化 |

### C 风格Atomics类型

以下是Atomics类型，也在该标头中定义。

| 包含型 | Atomics型 | 描述 |
| `bool` | <samp>Atomics布尔值</samp> |  |
| `char` | <samp>Atomics字符</samp> | *基本整数类型*的Atomics。这些是相应的完全专业化的类型定义<samp>Atomics</samp>类模板或此类专业化的基类。 |
| `signed char` | <samp>Atomics_schar</samp> |
| `unsigned char` | <samp>Atomicsuchar</samp> |
| `short` | <samp>Atomics短</samp> |
| `unsigned short` | <samp>Atomics_ushort</samp> |
| `int` | <samp>Atomics整型</samp> |
| `unsigned int` | <samp>Atomicsuint</samp> |
| `long` | <samp>Atomics长</samp> |
| `unsigned long` | <samp>Atomics_ulong</samp> |
| `long long` | <samp>Atomics长</samp> |
| `unsigned long long` | <samp>Atomics乌龙</samp> |
| `wchar_t` | <samp>Atomics_wchar_t</samp> |
| `char16_t` | <samp>Atomics字符16_t</samp> |
| `char32_t` | <samp>Atomics字符32_t</samp> |
| <samp>整数最大_t</samp> | <samp>Atomicsintmax_t</samp> | *基于宽度的积分的*Atomics（那些定义在<samp><cinttypes></samp>）。*其中每一个都是上述基本整型Atomics*之一的别名，或者是该类型的完全特化<samp>Atomics</samp>*具有扩展整数类型的*类模板。其中*N*是 8、16、32、64 或库支持的任何其他类型宽度中的一。 |
| <samp>uintmax_t</samp> | <samp>Atomicsuintmax_t</samp> |
| `int_least`*氮*`_t` | `atomic_int_least`*氮*`_t` |
| `uint_least`*氮*`_t` | `atomic_uint_least`*氮*`_t` |
| `int_fast`*氮*`_t` | `atomic_int_fast`*氮*`_t` |
| `uint_fast`*氮*`_t` | `atomic_uint_fast`*氮*`_t` |
| <samp>intptr_t</samp> | <samp>Atomicsintptr_t</samp> |
| <samp>uintptr_t</samp> | <samp>Atomics_uintptr_t</samp> |
| <samp>尺寸_t</samp> | <samp>Atomics大小t</samp> |
| <samp>ptrdiff_t</samp> | <samp>Atomicsptrdiff_t</samp> |

### Atomics类型的操作

&

| 先生。 | 操作与定义 |
| 1 | [Atomics无锁](/cpp_standard_library/cpp_atomic_is_lock_free.htm)它用于检查Atomics类型的操作是否是无锁的 |
| 2 | [Atomics存储和Atomics存储显式](/cpp_standard_library/cpp_atomic_store.htm)它自动用非Atomics参数替换Atomics对象的值 |
| 3 | [Atomics负载和Atomics负载显式](/cpp_standard_library/cpp_atomic_load.htm)它以Atomics方式获取存储在Atomics对象中的值 |
| 4 | [Atomics交换和Atomics交换显式](/cpp_standard_library/cpp_atomic_exchange.htm)它以Atomics方式用非Atomics参数替换Atomics对象的值，并返回Atomics对象的旧值 |
| 5 | [atomic_compare_exchange_weak＆atomic_compare_exchange_weak_explicit＆atomic_compare_exchange_strong＆atomic_compare_exchange_strong_explicit](/cpp_standard_library/cpp_atomic_compare_exchange.htm)它以Atomics方式将Atomics对象的值与非Atomics参数进行比较，如果相等则执行Atomics交换，如果不相等则执行Atomics加载 |
| 6 | [atomic_fetch_add 和atomic_fetch_add_explicit](/cpp_standard_library/cpp_atomic_fetch_add.htm)它将非Atomics值添加到Atomics对象并获取Atomics对象的先前值 |
| 7 | [atomic_fetch_sub 和atomic_fetch_sub_explicit](/cpp_standard_library/cpp_atomic_fetch_sub.htm)它从Atomics对象中减去非Atomics值并获得该Atomics的先前值 |
| 8 | [atomic_fetch_and 和atomic_fetch_and_explicit](/cpp_standard_library/cpp_atomic_fetch_and.htm)它将Atomics对象替换为与非Atomics参数进行逻辑与的结果，并获取Atomics对象的先前值 |
| 9 | [atomic_fetch_or 和atomic_fetch_or_explicit](/cpp_standard_library/cpp_atomic_fetch_or.htm)它将Atomics对象替换为与非Atomics参数进行逻辑或的结果，并获取Atomics对象的先前值 |
| 10 | [atomic_fetch_xor 和atomic_fetch_xor_explicit](/cpp_standard_library/cpp_atomic_fetch_xor.htm)它将Atomics对象替换为与非Atomics参数进行逻辑异或的结果，并获得Atomics对象的先前值 |

### 标志类型和操作

| 先生。 | 标志类型及定义 |
| 1 | [Atomics标志](/cpp_standard_library/cpp_atomic_flag.htm)无锁布尔Atomics类型 |
| 2 | [atomic_flag_test_and_set 和atomic_flag_test_and_set_explicit](/cpp_standard_library/cpp_atomic_flag_test_and_set.htm)它以Atomics方式将标志设置为 true 并返回其先前的值 |
| 3 | [atomic_flag_clear 和atomic_flag_clear_explicit](/cpp_standard_library/cpp_atomic_flag_clear.htm)它自动将标志的值设置为 false |