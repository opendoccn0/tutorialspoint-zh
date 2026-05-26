# Java.math.BigDecimal 类

## 介绍

`java.math.BigDecimal`类提供算术、比例操作、舍入、比较、散列和格式**转换**等操作。

`toString()`方法提供`BigDecimal`的规范表示。它使用户可以完全控制舍入Behave。

提供了两种类型的操作来操纵`BigDecimal`的范围 -
*   缩放/舍入操作
*   小数点移动运算

此类及其迭代器实现了`Comparable`接口的所有可选方法。

## 类声明

以下是`java.math.BigDecimal`类的声明-

```
public class BigDecimal
   extends Number
      implements Comparable<BigDecimal>
```

## 字段

以下是`java.math.BigDecimal`类的字段-
*   `static BigDecimal ONE` - 值 1，小数位数为 0。
*   `static int ROUND_CEILING` - 向正无穷大舍入的舍入模式。
*   `static int ROUND_DOWN` - 向零舍入的舍入模式。
*   `static int ROUND_FLOOR` - 向负无穷大舍入的舍入模式。
*   `static int ROUND_HALF_DOWN` - 舍入模式向“最近邻居”舍入，除非两个邻居等距，在这种情况下，向下舍入。
*   `static int ROUND_HALF_EVEN` - 舍入模式向“最近邻居”舍入，除非两个邻居等距，在这种情况下，向偶数邻居舍入。
*   `static int ROUND_HALF_UP` - 舍入模式向“最近邻居”舍入，除非两个邻居等距，在这种情况下向上舍入。
*   `static int ROUND_UNNECESSARY` - 舍入模式断言所请求的操作具有准确的结果，因此不需要舍入。
*   `static int ROUND_UP` - 从零舍入的舍入模式。
*   `static BigDecimal TEN` - 值 10，小数位数为 0。
*   `static BigDecimal ZERO` - 值 0，小数位数为 0。

## 类构造函数

| 先生。 | 构造函数及描述 |
| :--- | :--- |
| 1 | `BigDecimal(BigInteger val)` 此构造函数用于将`BigInteger`转换为`BigDecimal`。 |
| 2 | `BigDecimal(BigInteger unscaledVal, int scale)` 此构造函数用于将`BigInteger`未缩放值和`int`缩放值转换为`BigDecimal`。 |
| 3 | `BigDecimal(BigInteger unscaledVal, int scale, MathContext mc)` 此构造函数用于将`BigInteger`未缩放值和`int`缩放值转换为`BigDecimal`，并根据上下文设置进行舍入。 |
| 4 | `BigDecimal(BigInteger val, MathContext mc)` 此构造函数用于根据上下文设置将`BigInteger`转换为`BigDecimal`舍入。 |
| 5 | `BigDecimal(char[] in)` 此构造函数用于将`BigDecimal`的字符数组表示形式转换为`BigDecimal`，接受与`BigDecimal(String)`构造函数相同的字符序列。 |
| 6 | `BigDecimal(char[] in, int offset, int len)` 此构造函数用于将`BigDecimal`的字符数组表示形式转换为`BigDecimal`，接受与`BigDecimal(String)`构造函数相同的字符序列，同时允许指定子数组。 |
| 7 | `BigDecimal(char[] in, int offset, int len, MathContext mc)` 此构造函数用于将`BigDecimal`的字符数组表示形式转换为`BigDecimal`，接受与`BigDecimal(String)`构造函数相同的字符序列，同时允许指定子数组并根据上下文设置进行舍入。 |
| 8 | `BigDecimal(char[] in, MathContext mc)` 此构造函数用于将`BigDecimal`的字符数组表示形式转换为`BigDecimal`，接受与`BigDecimal(String)`构造函数相同的字符序列，并根据上下文设置进行舍入。 |
| 9 | `BigDecimal(double val)` 此构造函数用于将`double`转换为`BigDecimal`，后者是`double`的二进制浮点值的精确十进制表示形式。 |
| 10 | `BigDecimal(double val, MathContext mc)` 此构造函数用于将`double`转换为`BigDecimal`，并根据上下文设置进行舍入。 |
| 11 | `BigDecimal(int val)` 此构造函数用于将`int`转换为`BigDecimal`。 |
| 12 | `BigDecimal(int val, MathContext mc)` 此构造函数用于将`int`转换为`BigDecimal`，并根据上下文设置进行舍入。 |
| 13 | `BigDecimal(long val)` 此构造函数用于将`long`转换为`BigDecimal`。 |
| 14 | `BigDecimal(long val, MathContext mc)` 此构造函数用于将`BigInteger`转换为`BigDecimal`。 |
| 15 | `BigDecimal(String val)` 此构造函数用于将`BigDecimal`的字符串表示形式转换为`BigDecimal`。 |
| 16 | `BigDecimal(String val, MathContext mc)` 此构造函数用于将`BigDecimal`的字符串表示形式转换为`BigDecimal`，接受与`BigDecimal(String)`构造函数相同的字符串，并根据上下文设置进行舍入。 |

## 类方法

# BigDecimal 方法参考

1.  `abs()` - 此方法返回一个 `BigDecimal`，其值是此 `BigDecimal` 的绝对值，其小数位数是 `this.scale()`。
    *   详情：[/java/math/bigdecimal_abs.htm](/java/math/bigdecimal_abs.htm)

2.  `abs(MathContext mc)` - 此方法返回一个 `BigDecimal`，其值是此 `BigDecimal` 的绝对值，并根据上下文设置进行舍入。
    *   详情：[/java/math/bigdecimal_abs_mc.htm](/java/math/bigdecimal_abs_mc.htm)

3.  `add(BigDecimal augend)` - 此方法返回一个 `BigDecimal`，其值为 `(this + augend)`，其小数位数为 `max(this.scale(), augend.scale())`。
    *   详情：[/java/math/bigdecimal_add_augend.htm](/java/math/bigdecimal_add_augend.htm)

4.  `add(BigDecimal augend, MathContext mc)` - 此方法返回一个 `BigDecimal`，其值为 `(this + augend)`，并根据上下文设置进行舍入。
    *   详情：[/java/math/bigdecimal_add_augend_mc.htm](/java/math/bigdecimal_add_augend_mc.htm)

5.  `byteValueExact()` - 此方法将 `BigDecimal` 转换为字节，检查丢失的信息。
    *   详情：[/java/math/bigdecimal_bytevalueexact.htm](/java/math/bigdecimal_bytevalueexact.htm)

6.  `compareTo(BigDecimal val)` - 此方法将 `BigDecimal` 与指定的 `BigDecimal` 进行比较。
    *   详情：[/java/math/bigdecimal_compareto.htm](/java/math/bigdecimal_compareto.htm)

7.  `divide(BigDecimal divisor)` - 此方法返回一个 `BigDecimal`，其值为 `(this / divisor)`，其首选小数位数为 `(this.scale() - divisor.scale())`；如果无法表示精确的商（因为它具有非终止小数扩展），则会抛出 `ArithmeticException`。
    *   详情：[/java/math/bigdecimal_divide.htm](/java/math/bigdecimal_divide.htm)

8.  `divide(BigDecimal divisor, int roundingMode)` - 此方法返回一个 `BigDecimal`，其值为 `(this / divisor)`，其小数位数为 `this.scale()`。
    *   详情：[/java/math/bigdecimal_divide_roundingmode.htm](/java/math/bigdecimal_divide_roundingmode.htm)

9.  `divide(BigDecimal divisor, int scale, int roundingMode)` - 此方法返回一个 `BigDecimal`，其值为 `(this / divisor)`，其小数位数与指定的相同。
    *   详情：[/java/math/bigdecimal_divide_introundingmode_scale.htm](/java/math/bigdecimal_divide_introundingmode_scale.htm)

10. `divide(BigDecimal divisor, int scale, RoundingMode roundingMode)` - 此方法返回一个 `BigDecimal`，其值为 `(this / divisor)`，其小数位数与指定的相同。
    *   详情：[/java/math/bigdecimal_divide_rdroundingmode_scale.htm](/java/math/bigdecimal_divide_rdroundingmode_scale.htm)

11. `divide(BigDecimal divisor, MathContext mc)` - 此方法返回一个 `BigDecimal`，其值为 `(this / divisor)`，并根据上下文设置进行舍入。
    *   详情：[/java/math/bigdecimal_divide_mc.htm](/java/math/bigdecimal_divide_mc.htm)

12. `divide(BigDecimal divisor, RoundingMode roundingMode)` - 此方法返回一个 `BigDecimal`，其值为 `(this / divisor)`，其小数位数为 `this.scale()`。
    *   详情：[/java/math/bigdecimal_divide_rdroundingmode.htm](/java/math/bigdecimal_divide_rdroundingmode.htm)

13. `divideAndRemainder(BigDecimal divisor)` - 此方法返回一个两元素的 `BigDecimal` 数组，其中包含 `divideToIntegralValue` 的结果，后跟两个操作数的余数结果。
    *   详情：[/java/math/bigdecimal_divideandremainder.htm](/java/math/bigdecimal_divideandremainder.htm)

14. `divideAndRemainder(BigDecimal divisor, MathContext mc)` - 此方法返回一个两元素的 `BigDecimal` 数组，其中包含 `divideToIntegralValue` 的结果，后跟根据上下文设置进行舍入计算的两个操作数的余数结果。
    *   详情：[/java/math/bigdecimal_divideandremainder_mc.htm](/java/math/bigdecimal_divideandremainder_mc.htm)

15. `divideToIntegralValue(BigDecimal divisor)` - 此方法返回一个 `BigDecimal`，其值是向下舍入的商 `(this / divisor)` 的整数部分。
    *   详情：[/java/math/bigdecimal_dividetointegralvalue.htm](/java/math/bigdecimal_dividetointegralvalue.htm)

16. `divideToIntegralValue(BigDecimal divisor, MathContext mc)` - 此方法返回一个 `BigDecimal`，其值为 `(this / divisor)` 的整数部分。
    *   详情：[/java/math/bigdecimal_divideintegralvalue_mc.htm](/java/math/bigdecimal_divideintegralvalue_mc.htm)

17. `doubleValue()` - 此方法将 `BigDecimal` 转换为 `double`。
    *   详情：[/java/math/bigdecimal_doublevalue.htm](/java/math/bigdecimal_doublevalue.htm)

18. `equals(Object x)` - 此方法将 `BigDecimal` 与指定的 `Object` 进行比较是否相等。
    *   详情：[/java/math/bigdecimal_equals.htm](/java/math/bigdecimal_equals.htm)

19. `floatValue()` - 此方法将 `BigDecimal` 转换为 `float`。
    *   详情：[/java/math/bigdecimal_floatvalue.htm](/java/math/bigdecimal_floatvalue.htm)

20. `hashCode()` - 此方法返回此 `BigDecimal` 的哈希码。
    *   详情：[/java/math/bigdecimal_hashcode.htm](/java/math/bigdecimal_hashcode.htm)

21. `intValue()` - 此方法将 `BigDecimal` 转换为 `int`。
    *   详情：[/java/math/bigdecimal_intvalue.htm](/java/math/bigdecimal_intvalue.htm)

22. `intValueExact()` - 此方法将 `BigDecimal` 转换为 `int`，检查丢失的信息。
    *   详情：[/java/math/bigdecimal_intvalueexact.htm](/java/math/bigdecimal_intvalueexact.htm)

23. `longValue()` - 此方法将 `BigDecimal` 转换为 `long`。
    *   详情：[/java/math/bigdecimal_longvalue.htm](/java/math/bigdecimal_longvalue.htm)

24. `longValueExact()` - 此方法将 `BigDecimal` 转换为 `long`，检查丢失的信息。
    *   详情：[/java/math/bigdecimal_longvalueexact.htm](/java/math/bigdecimal_longvalueexact.htm)

25. `max(BigDecimal val)` - 此方法返回此 `BigDecimal` 和 `val` 的最大值。
    *   详情：[/java/math/bigdecimal_max.htm](/java/math/bigdecimal_max.htm)

26. `min(BigDecimal val)` - 此方法返回此 `BigDecimal` 和 `val` 的最小值。
    *   详情：[/java/math/bigdecimal_min.htm](/java/math/bigdecimal_min.htm)

27. `movePointLeft(int n)` - 此方法返回一个 `BigDecimal`，它相当于小数点向左移动 `n` 位的 `BigDecimal`。
    *   详情：[/java/math/bigdecimal_movepointleft.htm](/java/math/bigdecimal_movepointleft.htm)

28. `movePointRight(int n)` - 此方法返回一个 `BigDecimal`，它相当于小数点向右移动 `n` 位的 `BigDecimal`。
    *   详情：[/java/math/bigdecimal_movepointright.htm](/java/math/bigdecimal_movepointright.htm)

29. `multiply(BigDecimal multiplicand)` - 此方法返回一个 `BigDecimal`，其值为 `(this × multiplicand)`，其小数位数为 `(this.scale() + multiplicand.scale())`。
    *   详情：[/java/math/bigdecimal_multiply.htm](/java/math/bigdecimal_multiply.htm)

30. `multiply(BigDecimal multiplicand, MathContext mc)` - 此方法返回一个 `BigDecimal`，其值为 `(this × multiplicand)`，并根据上下文设置进行舍入。
    *   详情：[/java/math/bigdecimal_multiply_mc.htm](/java/math/bigdecimal_multiply_mc.htm)

31. `negate()` - 此方法返回一个 `BigDecimal`，其值为 `(-this)`，其小数位数为 `this.scale()`。
    *   详情：[/java/math/bigdecimal_negate.htm](/java/math/bigdecimal_negate.htm)

32. `negate(MathContext mc)` - 此方法返回一个 `BigDecimal`，其值为 `(-this)`，并根据上下文设置进行舍入。
    *   详情：[/java/math/bigdecimal_negate_mc.htm](/java/math/bigdecimal_negate_mc.htm)

33. `plus()` - 此方法返回一个 `BigDecimal`，其值为 `(+this)`，其小数位数为 `this.scale()`。
    *   详情：[/java/math/bigdecimal_plus.htm](/java/math/bigdecimal_plus.htm)

34. `plus(MathContext mc)` - 此方法返回一个 `BigDecimal`，其值为 `(+this)`，并根据上下文设置进行舍入。
    *   详情：[/java/math/bigdecimal_plus_mc.htm](/java/math/bigdecimal_plus_mc.htm)

35. `pow(int n)` - 此方法返回一个 `BigDecimal`，其值为 `(this^n)`，精确计算幂，精度不受限制。
    *   详情：[/java/math/bigdecimal_pow.htm](/java/math/bigdecimal_pow.htm)

36. `pow(int n, MathContext mc)` - 此方法返回一个 `BigDecimal`，其值为 `(this^n)`。
    *   详情：[/java/math/bigdecimal_pow_mc.htm](/java/math/bigdecimal_pow_mc.htm)

37. `precision()` - 此方法返回此 `BigDecimal` 的精度。
    *   详情：[/java/math/bigdecimal_precision.htm](/java/math/bigdecimal_precision.htm)

38. `remainder(BigDecimal divisor)` - 此方法返回一个 `BigDecimal`，其值为 `(this % divisor)`。
    *   详情：[/java/math/bigdecimal_remainder.htm](/java/math/bigdecimal_remainder.htm)

39. `remainder(BigDecimal divisor, MathContext mc)` - 此方法返回一个 `BigDecimal`，其值为 `(this % divisor)`，并根据上下文设置进行舍入。
    *   详情：[/java/math/bigdecimal_remainder_mc.htm](/java/math/bigdecimal_remainder_mc.htm)

40. `round(MathContext mc)` - 此方法返回根据 `MathContext` 设置舍入的 `BigDecimal`。
    *   详情：[/java/math/bigdecimal_round.htm](/java/math/bigdecimal_round.htm)

41. `scale()` - 此方法返回此 `BigDecimal` 的小数位数。
    *   详情：[/java/math/bigdecimal_scale.htm](/java/math/bigdecimal_scale.htm)

42. `scaleByPowerOfTen(int n)` - 此方法返回一个 `BigDecimal`，其数值等于 `(this * 10^n)`。
    *   详情：[/java/math/bigdecimal_scalebypoweroften.htm](/java/math/bigdecimal_scalebypoweroften.htm)

43. `setScale(int newScale)` - 此方法返回一个 `BigDecimal`，其小数位数为指定值，并且其值在数值上等于此 `BigDecimal`。
    *   详情：[/java/math/bigdecimal_setscale.htm](/java/math/bigdecimal_setscale.htm)

44. `setScale(int newScale, int roundingMode)` - 此方法返回一个 `BigDecimal`，其小数位数为指定值，其未缩放值是通过将此 `BigDecimal` 的未缩放值乘以或除以适当的 10 次幂来确定的，以保持其总体值。
    *   详情：[/java/math/bigdecimal_setscale_roundingmode.htm](/java/math/bigdecimal_setscale_roundingmode.htm)

45. `setScale(int newScale, RoundingMode roundingMode)` - 此方法返回一个 `BigDecimal`，其小数位数为指定值，其未缩放值是通过将此 `BigDecimal` 的未缩放值乘以或除以适当的 10 次幂来确定的，以保持其总体值。
    *   详情：[/java/math/bigdecimal_setscale_rm_roundingmode.htm](/java/math/bigdecimal_setscale_rm_roundingmode.htm)

46. `shortValueExact()` - 此方法将 `BigDecimal` 转换为 `short`，检查丢失的信息。
    *   详情：[/java/math/bigdecimal_shortvalueexact.htm](/java/math/bigdecimal_shortvalueexact.htm)

47. `signum()` - 此方法返回此 `BigDecimal` 的符号函数。
    *   详情：[/java/math/bigdecimal_signum.htm](/java/math/bigdecimal_signum.htm)

48. `stripTrailingZeros()` - 此方法返回一个 `BigDecimal`，它在数值上与此相同，但从表示形式中删除了所有尾随零。
    *   详情：[/java/math/bigdecimal_striptrailingzeros.htm](/java/math/bigdecimal_striptrailingzeros.htm)

49. `subtract(BigDecimal subtrahend)` - 此方法返回一个 `BigDecimal`，其值为 `(this - subtrahend)`，其小数位数为 `max(this.scale(), subtrahend.scale())`。
    *   详情：[/java/math/bigdecimal_subtract.htm](/java/math/bigdecimal_subtract.htm)

50. `subtract(BigDecimal subtrahend, MathContext mc)` - 此方法返回一个 `BigDecimal`，其值为 `(this - subtrahend)`，并根据上下文设置进行舍入。
    *   详情：[/java/math/bigdecimal_subtract_mc.htm](/java/math/bigdecimal_subtract_mc.htm)

51. `toBigInteger()` - 此方法将 `BigDecimal` 转换为 `BigInteger`。
    *   详情：[/java/math/bigdecimal_tobiginteger.htm](/java/math/bigdecimal_tobiginteger.htm)

52. `toBigIntegerExact()` - 此方法将 `BigDecimal` 转换为 `BigInteger`，检查丢失的信息。
    *   详情：[/java/math/bigdecimal_tobigintegerexact.htm](/java/math/bigdecimal_tobigintegerexact.htm)

53. `toEngineeringString()` - 此方法返回此 `BigDecimal` 的字符串表示形式，如果需要指数，则使用工程符号。
    *   详情：[/java/math/bigdecimal_toengineeringstring.htm](/java/math/bigdecimal_toengineeringstring.htm)

54. `toPlainString()` - 此方法返回此 `BigDecimal` 的字符串表示形式，不带指数字段。
    *   详情：[/java/math/bigdecimal_toplainstring.htm](/java/math/bigdecimal_toplainstring.htm)

55. `toString()` - 此方法返回此 `BigDecimal` 的字符串表示形式，如果需要指数，则使用科学计数法。
    *   详情：[/java/math/bigdecimal_tostring.htm](/java/math/bigdecimal_tostring.htm)

56. `ulp()` - 此方法返回 ulp 的大小，即此 `BigDecimal` 的最后一位单位。
    *   详情：[/java/math/bigdecimal_ulp.htm](/java/math/bigdecimal_ulp.htm)

57. `unscaledValue()` - 此方法返回一个 `BigInteger`，其值是此 `BigDecimal` 的未缩放值。
    *   详情：[/java/math/bigdecimal_unscaledvalue.htm](/java/math/bigdecimal_unscaledvalue.htm)

58. `valueOf(double val)` - 此方法使用 `Double.toString(double)` 方法提供的 `double` 规范字符串表示形式将 `double` 转换为 `BigDecimal`。
    *   详情：[/java/math/bigdecimal_valueof_double.htm](/java/math/bigdecimal_valueof_double.htm)

59. `valueOf(long val)` - 此方法将 `long` 值转换为小数位数为零的 `BigDecimal`。
    *   详情：[/java/math/bigdecimal_valueof_long.htm](/java/math/bigdecimal_valueof_long.htm)

60. `valueOf(long unscaledVal, int scale)` - 此方法将 `long` 未缩放值和 `int` 缩放值转换为 `BigDecimal`。
    *   详情：[/java/math/bigdecimal_valueof_scale.htm](/java/math/bigdecimal_valueof_scale.htm)