# C++ 库 -<ostream></ostream>

* * *

## 介绍

它是一个输出流对象，可以写入字符序列并表示其他类型的数据。提供特定成员来执行这些输出操作。

## 定义

以下是 std::ostream 的定义。

```
typedef basic_ostream<char> ostream;

```

## 参数

*   **charT** - 字符类型。

*   **特征**- 定义流对象使用的字符的基本属性的字符特征类。

### 会员类型

| 先生。 | 会员类型 | 定义 |
| 1 | [事件](/cpp_standard_library/cpp_ios_event.htm) | 键入以指示事件类型 |
| 2 | [事件回调](/cpp_standard_library/cpp_ios_event_callback.htm) | 事件回调函数类型 |
| 3 | [失败](/cpp_standard_library/cpp_ios_failure.htm) | 流异常的基类 |
| 4 | [fmt标志](/cpp_standard_library/cpp_ios_fmtflags.htm) | 流格式标志的类型 |
| 5 | [在里面](/cpp_standard_library/cpp_ios_init.htm) | 初始化标准流对象 |
| 6 | [iostate](/cpp_standard_library/cpp_ios_iostate.htm) | 流状态标志的类型 |
| 7 | [开放模式](/cpp_standard_library/cpp_ios_openmode.htm) | 流打开模式标志的类型 |
| 8 | [搜索目录](/cpp_standard_library/cpp_ios_seekdir.htm) | 流搜索方向标志的类型 |
| 9 | [basic_istream::哨兵](/cpp_standard_library/cpp_istream_sentry.htm) | 它用于准备输入流 |
| 10 | [seedirbasic_ostream::哨兵](/cpp_standard_library/cpp_ostream_sentry.htm) | 它用于准备输出流 |

### 公共会员功能

| 先生。 | 会员类型 | 定义 |
| 1 | [（构造函数）](/cpp_standard_library/cpp_ios_constructor.htm) | 构造对象（公共成员函数） |
| 2 | [（析构函数）](/cpp_standard_library/cpp_ios_destructor.htm) | 析构对象（公共成员函数） |

### 公共成员函数

| 先生。 | 会员功能 | 定义 |
| 1 | [计数](/cpp_standard_library/cpp_basic_ios_gcount.htm) | 它用于获取字符数 |
| 2 | [得到](/cpp_standard_library/cpp_basic_ios_get.htm) | 它用于获取字符 |
| 3 | [获取线](/cpp_standard_library/cpp_basic_ios_getline.htm) | 它用于获取线路 |
| 4 | [忽略](/cpp_standard_library/cpp_basic_ios_ignore.htm) | 它用于提取和丢弃字符 |
| 5 | [窥视](/cpp_standard_library/cpp_basic_ios_peek.htm) | 它用于查看下一个字符 |
| 6 | [读](/cpp_standard_library/cpp_basic_ios_read.htm) | 它用于读取数据块 |
| 7 | [读一些](/cpp_standard_library/cpp_basic_ios_readsome.htm) | 它用于读取缓冲区中可用的数据 |
| 8 | [放回去](/cpp_standard_library/cpp_basic_ios_putback.htm) | 它用于将字符放回 |
| 9 | [翁盖特](/cpp_standard_library/cpp_basic_ios_unget.htm) | 它用于取消获取字符 |

### 格式化输出

| 先生。 | 输出 | 定义 |
| 1 | [操作员>>](/cpp_standard_library/cpp_basic_iostream_operator.htm) | 它用于提取格式化输入 |

### 无格式输出

| 先生。 | 输出 | 定义 |
| 1 | [放](/cpp_standard_library/cpp_ostream_put.htm) | 它是用来放置字符的 |
| 2 | [写](/cpp_standard_library/cpp_ostream_write.htm) | 它用于写入数据块 |

### 定位

| 先生。 | 位置 | 定义 |
| 1 | [泰尔普](/cpp_standard_library/cpp_ostream_tellp.htm) | 它用于获取输出序列中的位置 |
| 2 | [寻找](/cpp_standard_library/cpp_ostream_seekp.htm) | 用于设置输出序列中的位置 |

### 同步

| 先生。 | 同步 | 定义 |
| 1 | [冲水](/cpp_standard_library/cpp_ostream_flush.htm) | 它用于刷新输出流缓冲区 |

### 受保护的成员函数

| 先生。 | 会员功能 | 定义 |
| 1 | [运算符=](/cpp_standard_library/cpp_basic_ios_operator_equal.htm) | 它用于移动分配 |
| 2 | [交换](/cpp_standard_library/cpp_basic_ios_swap.htm) | 它用于交换内部 |

### 从 basic_ios 继承的公共成员函数

| 先生。 | 会员类型 | 定义 |
| 1 | [好的](/cpp_standard_library/cpp_ios_good.htm) | 用于检查流状态是否良好 |
| 2 | [埃夫](/cpp_standard_library/cpp_ios_event_eof.htm) | 用于检查eofbit是否设置 |
| 3 | [失败](/cpp_standard_library/cpp_ios_fail.htm) | 它用于检查是否设置了failbit或badbit |
| 4 | [坏的](/cpp_standard_library/cpp_ios_bad.htm) | 用于检查badbit是否设置 |
| 5 | [操作员！](/cpp_standard_library/cpp_ios_operator.htm) | 评估流 |
| 6 | [状态](/cpp_standard_library/cpp_ios_rdstate.htm) | 它用于获取错误状态标志 |
| 7 | [设置状态](/cpp_standard_library/cpp_ios_setstate.htm) | 用于设置错误状态标志 |
| 8 | [清除](/cpp_standard_library/cpp_ios_clear.htm) | 用于设置错误状态标志 |
| 9 | [充满](/cpp_standard_library/cpp_ios_fill.htm) | 获取/设置填充字符 |
| 10 | [例外情况](/cpp_standard_library/cpp_ios_exceptions.htm) | 它用于获取/设置异常掩码 |
| 11 | [灌输](/cpp_standard_library/cpp_ios_imbue.htm) | 注入语言环境 |
| 12 | [领带](/cpp_standard_library/cpp_ios_tie.htm) | 它用于获取/设置绑定流 |
| 13 | [rdbuf](/cpp_standard_library/cpp_ios_rdbuf.htm) | 它用于获取/设置流缓冲区 |
| 14 | [狭窄的](/cpp_standard_library/cpp_ios_narrow.htm) | 窄字符 |
| 15 | [扩大](/cpp_standard_library/cpp_ios_widen.htm) | 加宽字符 |