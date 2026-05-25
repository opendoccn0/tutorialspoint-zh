# C++ 库 - `<iostream>`

## 描述

它用于标准输入/输出流库。

## 声明

以下是 `iostream` 函数的声明。

### C++98

```
Including this header may automatically include other headers, such as <ios>,
   <streambuf>, <istream>, <ostream> and/or <iosfwd>.
```

### C++11

```
Including <iostream> automatically includes also <ios>, <streambuf>, <istream>,
   <ostream> and <iosfwd>.
```

## 对象

`iostream` 的对象应该是这样的 -

### 窄字符 (`char`)

| 编号 | 对象 | 定义 |
| :--- | :--- | :--- |
| 1 | [`cin`](/cpp_standard_library/cpp_cin.htm) | 标准输入流 |
| 2 | [`cout`](/cpp_standard_library/cpp_cout.htm) | 标准输出流 |
| 3 | [`cerr`](/cpp_standard_library/cpp_cerr.htm) | 错误的标准输出流 |
| 4 | [`clog`](/cpp_standard_library/cpp_clog.htm) | 用于记录的标准输出流 |

### 宽字符 (`wchar_t`)

| 编号 | 对象 | 定义 |
| :--- | :--- | :--- |
| 1 | [`wcin`](/cpp_standard_library/cpp_wcin.htm) | 标准输入流（宽） |
| 2 | [`wcout`](/cpp_standard_library/cpp_wcout.htm) | 标准输出流（宽） |
| 3 | [`wcerr`](/cpp_standard_library/cpp_wcerr.htm) | 错误的标准输出流（宽） |
| 4 | [`wclog`](/cpp_standard_library/cpp_wclog.htm) | 用于记录的标准输出流（宽） |