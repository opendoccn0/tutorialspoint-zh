# C 库 - limit.h

`limit.h`标头确定各种变量类型的各种属性。此头文件中定义的宏限制了各种变量类型（如`char`、`int`和`long`）的值。

这些限制指定变量不能存储超出这些限制的任何值，例如无符号字符最多可以存储255的最大值。

## 库宏

以下值是特定于实现的，并使用`#define`指令定义，但这些值不得低于此处给出的值。

| 宏 | 价值 | 描述 |
| :--- | :--- | :--- |
| `CHAR_BIT` | 8 | 定义一个字节中的位数。 |
| `SCHAR_MIN` | -128 | 定义有符号字符的最小值。 |
| `SCHAR_MAX` | +127 | 定义有符号字符的最大值。 |
| `UCHAR_MAX` | 255 | 定义无符号字符的最大值。 |
| `CHAR_MIN` | -128 | 定义`char`类型的最小值，如果`char`表示负值，则其值将等于`SCHAR_MIN`，否则为零。 |
| `CHAR_MAX` | +127 | 定义`char`类型的值，如果`char`表示负值，则其值将等于`SCHAR_MAX`，否则为`UCHAR_MAX`。 |
| `MB_LEN_MAX` | 16 | 定义多字节字符中的最大字节数。 |
| `SHRT_MIN` | -32768 | 定义短整型的最小值。 |
| `SHRT_MAX` | +32767 | 定义短整型的最大值。 |
| `USHRT_MAX` | 65535 | 定义无符号短整型的最大值。 |
| `INT_MIN` | -2147483648 | 定义`int`的最小值。 |
| `INT_MAX` | +2147483647 | 定义`int`的最大值。 |
| `UINT_MAX` | 4294967295 | 定义无符号整型的最大值。 |
| `LONG_MIN` | -9223372036854775808 | 定义`long int`的最小值。 |
| `LONG_MAX` | +9223372036854775807 | 定义`long int`的最大值。 |
| `ULONG_MAX` | 18446744073709551615 | 定义`unsigned long int`的最大值。 |

## 例子

以下示例显示了`limit.h`文件中定义的一些常量的用法。

[现场演示](http://tpcg.io/MYWu7P)

```c
#include <stdio.h>
#include <limits.h>

int main() {
   printf("The number of bits in a byte %d\n", CHAR_BIT);
   printf("The minimum value of SIGNED CHAR = %d\n", SCHAR_MIN);
   printf("The maximum value of SIGNED CHAR = %d\n", SCHAR_MAX);
   printf("The maximum value of UNSIGNED CHAR = %d\n", UCHAR_MAX);
   printf("The minimum value of SHORT INT = %d\n", SHRT_MIN);
   printf("The maximum value of SHORT INT = %d\n", SHRT_MAX);
   printf("The minimum value of INT = %d\n", INT_MIN);
   printf("The maximum value of INT = %d\n", INT_MAX);
   printf("The minimum value of CHAR = %d\n", CHAR_MIN);
   printf("The maximum value of CHAR = %d\n", CHAR_MAX);
   printf("The minimum value of LONG = %ld\n", LONG_MIN);
   printf("The maximum value of LONG = %ld\n", LONG_MAX);
   return(0);
}
```

让我们编译并运行上面的程序，将产生以下结果：

```
The number of bits in a byte 8
The minimum value of SIGNED CHAR = -128
The maximum value of SIGNED CHAR = 127
The maximum value of UNSIGNED CHAR = 255
The minimum value of SHORT INT = -32768
The maximum value of SHORT INT = 32767
The minimum value of INT = -2147483648
The maximum value of INT = 2147483647
The minimum value of CHAR = -128
The maximum value of CHAR = 127
The minimum value of LONG = -9223372036854775808
The maximum value of LONG = 9223372036854775807
```