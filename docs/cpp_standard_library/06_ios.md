# C++ 库 -

* * *

## 介绍

C++ 标准库提供了一组广泛的输入/输出功能，我们将在后续章节中看到这些功能。本章将讨论 C++ 编程所需的非常基本和最常见的 I/O 操作。

IOStream 类层次结构的输入输出基类和类型如下所示 -

### 类型

### 类模板

| 先生。 | 会员类型 | 定义 |
| 1 | [基本的ios](/cpp_standard_library/cpp_basic_ios.htm) | 流的基类（类型相关的组件 |
| 2 | [自由位置](/cpp_standard_library/cpp_fpos.htm) | 流位置类模板 |

### 课程

| 先生。 | 会员类型 | 定义 |
| 1 | [IOS](/cpp_standard_library/cpp_ios_ios.htm) | 流的基类（类型相关组件） |
| 2 | [ios_base](/cpp_standard_library/cpp_ios_base.htm) | 流的基类 |
| 3 | [威奥斯](/cpp_standard_library/cpp_wios.htm) | 宽字符流的基类 |

### 其他类型

| 先生。 | 会员类型 | 定义 |
| 1 | [io_错误](/cpp_standard_library/cpp_io_errc.htm) | 输入/输出错误条件 |
| 2 | [流化](/cpp_standard_library/cpp_streamoff.htm) | 流偏移类型 |
| 3 | [流位置](/cpp_standard_library/cpp_streampos.htm) | 流位置类型 |
| 4 | [流大小](/cpp_standard_library/cpp_streamsize.htm) | 码流大小类型 |
| 5 | [流媒体位置](/cpp_standard_library/cpp_wstreampos.htm) | 宽流位型 |

### 格式标志操纵器（函数）

独立标志（打开）-

| 先生。 | 会员类型 | 定义 |
| 1 | [布尔阿尔法](/cpp_standard_library/cpp_ios_boolalpha.htm) | 字母数字布尔值 |
| 2 | [展示基地](/cpp_standard_library/cpp_showbase.htm) | 显示数字基本前缀 |
| 3 | [表演点](/cpp_standard_library/cpp_showpoint.htm) | 显示小数点 |
| 4 | [秀波](/cpp_standard_library/cpp_showpos.htm) | 显示出积极的迹象 |
| 5 | [跳过ws](/cpp_standard_library/cpp_skipws.htm) | 跳过空格 |
| 6 | [单元缓冲区](/cpp_standard_library/cpp_unitbuf.htm) | 插入后刷新缓冲区 |
| 7 | [大写](/cpp_standard_library/cpp_uppercase.htm) | 生成大写字母 |

独立标志（关闭）-

| 先生。 | 会员类型 | 定义 |
| 1 | [诺布尔阿尔法](/cpp_standard_library/cpp_noboolalpha.htm) | 没有字母数字布尔值 |
| 2 | [没有秀基地](/cpp_standard_library/cpp_noshowbase.htm) | 不显示数字前缀 |
| 3 | [没有表演点](/cpp_standard_library/cpp_noshowpoint.htm) | 不显示小数点 |
| 4 | [没有显示位置](/cpp_standard_library/cpp_noshowpos.htm) | 没有表现出积极的迹象 |
| 5 | [诺斯基普斯](/cpp_standard_library/cpp_noskipws.htm) | 不要跳过空格 |
| 6 | [名词缓冲区](/cpp_standard_library/cpp_nounitbuf.htm) | 插入后请勿强行冲水 |
| 7 | [没有大写](/cpp_standard_library/cpp_nouppercase.htm) | 不生成大写字母 |

数字基本格式标志（“basefield”标志） -

| 先生。 | 会员类型 | 定义 |
| 1 | [十二月](/cpp_standard_library/cpp_dec.htm) | 使用十进制基数 |
| 2 | [十六进制](/cpp_standard_library/cpp_hex.htm) | 使用十六进制基数 |
| 3 | [十月](/cpp_standard_library/cpp_oct.htm) | 使用八进制 |

浮点格式标志（“floatfield”标志） -

| 先生。 | 会员类型 | 定义 |
| 1 | [固定的](/cpp_standard_library/cpp_fixed.htm) | 使用固定浮点表示法 |
| 2 | [科学的](/cpp_standard_library/cpp_scientific.htm) | 使用科学浮点表示法 |

调整格式标志（“调整字段”标志）-

| 先生。 | 会员类型 | 定义 |
| 1 | [内部的](/cpp_standard_library/cpp_internal.htm) | 通过在内部位置插入字符来调整字段 |
| 2 | [左边](/cpp_standard_library/cpp_left.htm) | 向左调整输出 |
| 3 | [正确的](/cpp_standard_library/cpp_right.htm) | 向右调整输出 |