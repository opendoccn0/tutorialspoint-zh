# C 库 - `<math.h>`

`math.h` 标头定义了各种数学函数和一个宏。该库中的所有可用函数均采用 `double` 作为参数并返回 `double` 作为结果。

## 库宏

该库中仅定义了一个宏：

| No. | 宏及描述 |
| --- | --- |
| 1 | `HUGE_VAL`：当函数的结果可能无法表示为浮点数时，使用此宏。如果正确结果的幅度太大而无法表示，则该函数将 `errno` 设置为 `ERANGE` 以指示范围错误，并返回由宏 `HUGE_VAL` 或其否定 (`-HUGE_VAL`) 命名的特定的非常大的值。如果结果的幅度太小，则返回零值。在这种情况下，`errno` 可能会也可能不会设置为 `ERANGE`。 |

## 库函数

以下是头文件 `math.h` 中定义的函数：

| No. | 函数说明 |
| --- | --- |
| 1 | `double acos(double x)`：返回 `x` 的反余弦值（以弧度表示）。 |
| 2 | `double asin(double x)`：返回 `x` 的反正弦值（以弧度表示）。 |
| 3 | `double atan(double x)`：返回 `x` 的反正切值（以弧度表示）。 |
| 4 | `double atan2(double y, double x)`：根据两个值的符号返回以弧度为单位的 `y/x` 反正切，以确定正确的象限。 |
| 5 | `double cos(double x)`：返回弧度角 `x` 的余弦。 |
| 6 | `double cosh(double x)`：返回 `x` 的双曲余弦。 |
| 7 | `double sin(double x)`：返回弧度角 `x` 的正弦值。 |
| 8 | `double sinh(double x)`：返回 `x` 的双曲正弦值。 |
| 9 | `double tanh(double x)`：返回 `x` 的双曲正切。 |
| 10 | `double exp(double x)`：返回 `e` 的 `x` 次方值。 |
| 11 | `double frexp(double x, int *exponent)`：返回值是尾数，`exponent` 指向的整数是指数。结果值为 `x = 尾数 * 2 ^ 指数`。 |
| 12 | `double ldexp(double x, int exponent)`：返回 `x` 乘以 2 的 `exponent` 次方。 |
| 13 | `double log(double x)`：返回 `x` 的自然对数（以 `e` 为底的对数）。 |
| 14 | `double log10(double x)`：返回 `x` 的常用对数（以 `10` 为底的对数）。 |
| 15 | `double modf(double x, double *integer)`：返回值是小数部分（小数点后的部分），并将整数部分设置为 `integer`。 |
| 16 | `double pow(double x, double y)`：返回 `x` 的 `y` 次方。 |
| 17 | `double sqrt(double x)`：返回 `x` 的平方根。 |
| 18 | `double ceil(double x)`：返回大于或等于 `x` 的最小整数值。 |
| 19 | `double fabs(double x)`：返回 `x` 的绝对值。 |
| 20 | `double floor(double x)`：返回小于或等于 `x` 的最大整数值。 |
| 21 | `double fmod(double x, double y)`：返回 `x` 除以 `y` 的余数。 |