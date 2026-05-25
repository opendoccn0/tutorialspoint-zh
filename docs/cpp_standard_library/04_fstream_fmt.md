# C++ 标准库 - `<fstream>`

## 介绍

该数据类型一般代表文件流，具有`ofstream`和`ifstream`的能力，即可以创建文件、向文件写入信息以及从文件读取信息。

## 定义

以下是`std::fstream`的定义。

```cpp
template<
   class CharT, 
   class Traits = std::char_traits<CharT>> 
class basic_fstream : public std::basic_iostream<CharT, Traits>
```

## 参数

*   `CharT` - 别名为成员`char_type`。
*   `Traits` - 别名为成员`traits_type`。

## 成员类型

以下成员类型可以用作成员函数的参数或返回类型。

| 序号 | 成员类型 | 定义 |
| :--- | :--- | :--- |
| 1 | `char_type` | 字符类型 |
| 2 | `traits_type` | 特征类型 |
| 3 | `int_type` | 常量值类型 |
| 4 | `pos_type` | 位置类型 |
| 5 | `off_type` | 偏移类型 |
| 6 | `openmode` | 打开模式类型 |

## 来自 `<fstream>` 的函数

以下是`<fstream>`中所有方法的列表。

### 成员函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`fstream::close`](/cpp_standard_library/cpp_fstream_close.htm) - 关闭当前与该对象关联的文件，将其与流解除关联。 |
| 2 | [`fstream::is_open`](/cpp_standard_library/cpp_fstream_is_open.htm) - 返回流当前是否与文件关联。 |
| 3 | [`fstream::open`](/cpp_standard_library/cpp_fstream_open.htm) - 打开由参数`filename`标识的文件，并将其与流对象关联。 |
| 4 | [`fstream::operator=`](/cpp_standard_library/cpp_fstream_operator.htm) - 返回一个指向数组开头的常量迭代器。 |
| 5 | [`fstream::rdbuf`](/cpp_standard_library/cpp_fstream_rdbuf.htm) - 返回指向内部`filebuf`对象的指针。 |
| 6 | [`fstream::swap`](/cpp_standard_library/cpp_fstream_swap.htm) - 交换`x`和`*this`之间的所有内部数据。 |

### 非成员重载函数

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`swap(fstream& x, fstream& y)`](/cpp_standard_library/cpp_fstream_swap_free.htm) - 交换`fstream`对象`x`和`y`的值。 |