# C++ 库

## 介绍

C++ 标准库提供了一组广泛的输入/输出功能，我们将在后续章节中看到这些功能。本章将讨论 C++ 编程所需的非常基本和最常见的 I/O 操作。

`IOStream` 类层次结构的输入输出基类和类型如下所示：

### 类型

### 类模板

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | [`basic_ios`](/cpp_standard_library/cpp_basic_ios.htm) | 流的基类（类型相关的组件） |
| 2 | [`fpos`](/cpp_standard_library/cpp_fpos.htm) | 流位置类模板 |

### 类

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | [`ios`](/cpp_standard_library/cpp_ios_ios.htm) | 流的基类（类型相关组件） |
| 2 | [`ios_base`](/cpp_standard_library/cpp_ios_base.htm) | 流的基类 |
| 3 | [`wios`](/cpp_standard_library/cpp_wios.htm) | 宽字符流的基类 |

### 其他类型

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | [`io_errc`](/cpp_standard_library/cpp_io_errc.htm) | 输入/输出错误条件 |
| 2 | [`streamoff`](/cpp_standard_library/cpp_streamoff.htm) | 流偏移类型 |
| 3 | [`streampos`](/cpp_standard_library/cpp_streampos.htm) | 流位置类型 |
| 4 | [`streamsize`](/cpp_standard_library/cpp_streamsize.htm) | 流大小类型 |
| 5 | [`wstreampos`](/cpp_standard_library/cpp_wstreampos.htm) | 宽流位置类型 |

### 格式标志操纵器（函数）

独立标志（打开）：

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | [`boolalpha`](/cpp_standard_library/cpp_ios_boolalpha.htm) | 字母数字布尔值 |
| 2 | [`showbase`](/cpp_standard_library/cpp_showbase.htm) | 显示数字基本前缀 |
| 3 | [`showpoint`](/cpp_standard_library/cpp_showpoint.htm) | 显示小数点 |
| 4 | [`showpos`](/cpp_standard_library/cpp_showpos.htm) | 显示正号 |
| 5 | [`skipws`](/cpp_standard_library/cpp_skipws.htm) | 跳过空格 |
| 6 | [`unitbuf`](/cpp_standard_library/cpp_unitbuf.htm) | 插入后刷新缓冲区 |
| 7 | [`uppercase`](/cpp_standard_library/cpp_uppercase.htm) | 生成大写字母 |

独立标志（关闭）：

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | [`noboolalpha`](/cpp_standard_library/cpp_noboolalpha.htm) | 不使用字母数字布尔值 |
| 2 | [`noshowbase`](/cpp_standard_library/cpp_noshowbase.htm) | 不显示数字前缀 |
| 3 | [`noshowpoint`](/cpp_standard_library/cpp_noshowpoint.htm) | 不显示小数点 |
| 4 | [`noshowpos`](/cpp_standard_library/cpp_noshowpos.htm) | 不显示正号 |
| 5 | [`noskipws`](/cpp_standard_library/cpp_noskipws.htm) | 不跳过空格 |
| 6 | [`nounitbuf`](/cpp_standard_library/cpp_nounitbuf.htm) | 插入后不强制刷新 |
| 7 | [`nouppercase`](/cpp_standard_library/cpp_nouppercase.htm) | 不生成大写字母 |

数字基本格式标志（“basefield”标志）：

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | [`dec`](/cpp_standard_library/cpp_dec.htm) | 使用十进制基数 |
| 2 | [`hex`](/cpp_standard_library/cpp_hex.htm) | 使用十六进制基数 |
| 3 | [`oct`](/cpp_standard_library/cpp_oct.htm) | 使用八进制 |

浮点格式标志（“floatfield”标志）：

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | [`fixed`](/cpp_standard_library/cpp_fixed.htm) | 使用固定浮点表示法 |
| 2 | [`scientific`](/cpp_standard_library/cpp_scientific.htm) | 使用科学浮点表示法 |

调整格式标志（“adjustfield”标志）：

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | [`internal`](/cpp_standard_library/cpp_internal.htm) | 通过在内部位置插入字符来调整字段 |
| 2 | [`left`](/cpp_standard_library/cpp_left.htm) | 向左调整输出 |
| 3 | [`right`](/cpp_standard_library/cpp_right.htm) | 向右调整输出 |