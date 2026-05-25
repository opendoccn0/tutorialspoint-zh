# C++ 标准库 - ostream

## 介绍

它是一个输出流对象，可以写入字符序列并表示其他类型的数据。提供特定成员来执行这些输出操作。

## 定义

以下是 `std::ostream` 的定义。

```
typedef basic_ostream<char> ostream;
```

## 参数

*   `charT` - 字符类型。
*   `traits` - 定义流对象使用的字符的基本属性的字符特征类。

### 成员类型

| No. | 成员类型 | 定义 |
| --- | --- | --- |
| 1 | [`event`](/cpp_standard_library/cpp_ios_event.htm) | 键入以指示事件类型 |
| 2 | [`event_callback`](/cpp_standard_library/cpp_ios_event_callback.htm) | 事件回调函数类型 |
| 3 | [`failure`](/cpp_standard_library/cpp_ios_failure.htm) | 流异常的基类 |
| 4 | [`fmtflags`](/cpp_standard_library/cpp_ios_fmtflags.htm) | 流格式标志的类型 |
| 5 | [`Init`](/cpp_standard_library/cpp_ios_init.htm) | 初始化标准流对象 |
| 6 | [`iostate`](/cpp_standard_library/cpp_ios_iostate.htm) | 流状态标志的类型 |
| 7 | [`openmode`](/cpp_standard_library/cpp_ios_openmode.htm) | 流打开模式标志的类型 |
| 8 | [`seekdir`](/cpp_standard_library/cpp_ios_seekdir.htm) | 流搜索方向标志的类型 |
| 9 | [`basic_istream::sentry`](/cpp_standard_library/cpp_istream_sentry.htm) | 它用于准备输入流 |
| 10 | [`basic_ostream::sentry`](/cpp_standard_library/cpp_ostream_sentry.htm) | 它用于准备输出流 |

### 公共成员函数

| No. | 成员函数 | 定义 |
| --- | --- | --- |
| 1 | [`(构造函数)`](/cpp_standard_library/cpp_ios_constructor.htm) | 构造对象（公共成员函数） |
| 2 | [`(析构函数)`](/cpp_standard_library/cpp_ios_destructor.htm) | 析构对象（公共成员函数） |

### 公共成员函数

| No. | 成员函数 | 定义 |
| --- | --- | --- |
| 1 | [`gcount`](/cpp_standard_library/cpp_basic_ios_gcount.htm) | 它用于获取字符数 |
| 2 | [`get`](/cpp_standard_library/cpp_basic_ios_get.htm) | 它用于获取字符 |
| 3 | [`getline`](/cpp_standard_library/cpp_basic_ios_getline.htm) | 它用于获取线路 |
| 4 | [`ignore`](/cpp_standard_library/cpp_basic_ios_ignore.htm) | 它用于提取和丢弃字符 |
| 5 | [`peek`](/cpp_standard_library/cpp_basic_ios_peek.htm) | 它用于查看下一个字符 |
| 6 | [`read`](/cpp_standard_library/cpp_basic_ios_read.htm) | 它用于读取数据块 |
| 7 | [`readsome`](/cpp_standard_library/cpp_basic_ios_readsome.htm) | 它用于读取缓冲区中可用的数据 |
| 8 | [`putback`](/cpp_standard_library/cpp_basic_ios_putback.htm) | 它用于将字符放回 |
| 9 | [`unget`](/cpp_standard_library/cpp_basic_ios_unget.htm) | 它用于取消获取字符 |

### 格式化输出

| No. | 输出 | 定义 |
| --- | --- | --- |
| 1 | [`operator>>`](/cpp_standard_library/cpp_basic_iostream_operator.htm) | 它用于提取格式化输入 |

### 无格式输出

| No. | 输出 | 定义 |
| --- | --- | --- |
| 1 | [`put`](/cpp_standard_library/cpp_ostream_put.htm) | 它是用来放置字符的 |
| 2 | [`write`](/cpp_standard_library/cpp_ostream_write.htm) | 它用于写入数据块 |

### 定位

| No. | 位置 | 定义 |
| --- | --- | --- |
| 1 | [`tellp`](/cpp_standard_library/cpp_ostream_tellp.htm) | 它用于获取输出序列中的位置 |
| 2 | [`seekp`](/cpp_standard_library/cpp_ostream_seekp.htm) | 用于设置输出序列中的位置 |

### 同步

| No. | 同步 | 定义 |
| --- | --- | --- |
| 1 | [`flush`](/cpp_standard_library/cpp_ostream_flush.htm) | 它用于刷新输出流缓冲区 |

### 受保护的成员函数

| No. | 成员函数 | 定义 |
| --- | --- | --- |
| 1 | [`operator=`](/cpp_standard_library/cpp_basic_ios_operator_equal.htm) | 它用于移动分配 |
| 2 | [`swap`](/cpp_standard_library/cpp_basic_ios_swap.htm) | 它用于交换内部 |

### 从 basic_ios 继承的公共成员函数

| No. | 成员函数 | 定义 |
| --- | --- | --- |
| 1 | [`good`](/cpp_standard_library/cpp_ios_good.htm) | 用于检查流状态是否良好 |
| 2 | [`eof`](/cpp_standard_library/cpp_ios_eof.htm) | 用于检查eofbit是否设置 |
| 3 | [`fail`](/cpp_standard_library/cpp_ios_fail.htm) | 它用于检查是否设置了failbit或badbit |
| 4 | [`bad`](/cpp_standard_library/cpp_ios_bad.htm) | 用于检查badbit是否设置 |
| 5 | [`operator!`](/cpp_standard_library/cpp_ios_operator.htm) | 评估流 |
| 6 | [`rdstate`](/cpp_standard_library/cpp_ios_rdstate.htm) | 它用于获取错误状态标志 |
| 7 | [`setstate`](/cpp_standard_library/cpp_ios_setstate.htm) | 用于设置错误状态标志 |
| 8 | [`clear`](/cpp_standard_library/cpp_ios_clear.htm) | 用于设置错误状态标志 |
| 9 | [`fill`](/cpp_standard_library/cpp_ios_fill.htm) | 获取/设置填充字符 |
| 10 | [`exceptions`](/cpp_standard_library/cpp_ios_exceptions.htm) | 它用于获取/设置异常掩码 |
| 11 | [`imbue`](/cpp_standard_library/cpp_ios_imbue.htm) | 注入语言环境 |
| 12 | [`tie`](/cpp_standard_library/cpp_ios_tie.htm) | 它用于获取/设置绑定流 |
| 13 | [`rdbuf`](/cpp_standard_library/cpp_ios_rdbuf.htm) | 它用于获取/设置流缓冲区 |
| 14 | [`narrow`](/cpp_standard_library/cpp_ios_narrow.htm) | 窄字符 |
| 15 | [`widen`](/cpp_standard_library/cpp_ios_widen.htm) | 加宽字符 |