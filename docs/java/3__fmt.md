# Java.math.BigInteger 类

## 介绍

`java.math.BigInteger`类提供与所有 Java 原始整数运算符以及`java.lang.Math`中所有相关方法类似的操作。

它还提供模算术、GCD 计算、素数测试、素数生成、位操作和一些其他杂项操作的操作。所有操作的Behave就好像 BigIntegers 用补码表示法表示一样。

算术运算和按位逻辑运算的语义分别与Java的整数算术运算符和Java的按位整数运算符类似。移位操作的语义扩展了 Java 移位运算符的语义，以允许负移位距离。

比较运算执行有符号整数比较。提供模算术运算来计算余数、执行求幂和计算乘法逆元。位运算对其操作数的二进制补码表示的单个位进行操作。

当为任何输入参数传递 null 对象引用时，此类中的所有方法和构造函数都会引发`NullPointerException`。

## 类声明

以下是`java.math.BigInteger`类的声明-

```
public class BigInteger
   extends Number
      implements Comparable<BigInteger>
```

## 场地

以下是`java.math.BigInteger`类的字段-

*   `static BigInteger ONE` - BigInteger 常量一。
*   `static BigInteger TEN` - BigInteger 常量 10。
*   `static BigInteger ZERO` - BigInteger 常量零。

## 类构造函数

| 先生。 | 构造函数及描述 |
| :--- | :--- |
| 1 | `BigInteger(byte[] val)` 此构造函数用于将包含 BigInteger 的补码二进制表示形式的字节数组转换为 BigInteger。 |
| 2 | `BigInteger(int signum, byte[] magnitude)` 此构造函数用于将 BigInteger 的符号数值表示形式转换为 BigInteger。 |
| 3 | `BigInteger(int bitLength, int certainty, Random rnd)` 此构造函数用于构造一个随机生成的正 BigInteger，该整数可能是素数，具有指定的 bitLength。 |
| 4 | `BigInteger(int numBits, Random rnd)` 此构造函数用于构造随机生成的 BigInteger，均匀分布在 0 到 (2^(numBits) - 1)（含）范围内。 |
| 5 | `BigInteger(String val)` 此构造函数用于将 BigInteger 的十进制 String 表示形式转换为 BigInteger。 |
| 6 | `BigInteger(String val, int radix)` 此构造函数用于将指定基数中 BigInteger 的字符串表示形式转换为 BigInteger。 |

## 类方法

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | [`BigInteger abs()`](/java/math/biginteger_abs.htm) 此方法返回一个 BigInteger，其值是该 BigInteger 的绝对值。 |
| 2 | [`BigInteger add(BigInteger val)`](/java/math/biginteger_add.htm) 此方法返回一个 BigInteger，其值为 (this + val)。 |
| 3 | [`BigInteger and(BigInteger val)`](/java/math/biginteger_and.htm) 此方法返回一个 BigInteger，其值为 (this & val)。 |
| 4 | [`BigInteger andNot(BigInteger val)`](/java/math/biginteger_andnot.htm) 此方法返回一个 BigInteger，其值为 (this & ~val)。 |
| 5 | [`int bitCount()`](/java/math/biginteger_bitcount.htm) 此方法返回此 BigInteger 的二进制补码表示形式中与其符号位不同的位数。 |
| 6 | [`int bitLength()`](/java/math/biginteger_bitlength.htm) 此方法返回此 BigInteger 的最小二进制补码表示形式的位数，不包括符号位。 |
| 7 | [`BigInteger clearBit(int n)`](/java/math/biginteger_clearbit.htm) 此方法返回一个 BigInteger，其值等于此 BigInteger 且指定位被清零。 |
| 8 | [`int compareTo(BigInteger val)`](/java/math/biginteger_compareto.htm) 此方法将此 BigInteger 与指定的 BigInteger 进行比较。 |
| 9 | [`BigInteger divide(BigInteger val)`](/java/math/biginteger_divide.htm) 此方法返回一个 BigInteger，其值为 (this / val)。 |
| 10 | [`BigInteger[] divideAndRemainder(BigInteger val)`](/java/math/biginteger_divideandremainder.htm) 此方法返回一个由两个 BigIntegers 组成的数组，其中包含 (this / val) 后跟 (this % val)。 |
| 11 | [`double doubleValue()`](/java/math/biginteger_doublevalue.htm) 此方法将此 BigInteger 转换为 double。 |
| 12 | [`boolean equals(Object x)`](/java/math/biginteger_equals.htm) 此方法将此 BigInteger 与指定的 Object 进行比较以确定是否相等。 |
| 13 | [`BigInteger flipBit(int n)`](/java/math/biginteger_flipbit.htm) 此方法返回一个 BigInteger，其值等于此 BigInteger 指定位翻转的值。 |
| 14 | [`float floatValue()`](/java/math/biginteger_floatvalue.htm) 此方法将此 BigInteger 转换为浮点数。 |
| 15 | [`BigInteger gcd(BigInteger val)`](/java/math/biginteger_gcd.htm) 此方法返回一个 BigInteger，其值为abs(this) 和abs(val) 的最大公约数。 |
| 16 | [`int getLowestSetBit()`](/java/math/biginteger_getlowestsetbit.htm) 此方法返回此 BigInteger 中最右边（最低位）一位的索引（最右边一位右侧的零位的数量）。 |
| 17 | [`int hashCode()`](/java/math/biginteger_hashcode.htm) 此方法返回此 BigInteger 的哈希码。 |
| 18 | [`int intValue()`](/java/math/biginteger_intvalue.htm) 此方法将此 BigInteger 转换为 int。 |
| 19 | [`boolean isProbablePrime(int certainty)`](/java/math/biginteger_isprobableprime.htm) 如果此 BigInteger 可能是素数，则此方法返回 true；如果它肯定是合数，则返回 false。 |
| 20 | [`long longValue()`](/java/math/biginteger_longvalue.htm) 此方法将此 BigInteger 转换为 long。 |
| 21 | [`BigInteger max(BigInteger val)`](/java/math/biginteger_max.htm) 此方法返回此 BigInteger 和 val 的最大值。 |
| 22 | [`BigInteger min(BigInteger val)`](/java/math/biginteger_min.htm) 此方法返回此 BigInteger 和 val 的最小值。 |
| 23 | [`BigInteger mod(BigInteger m)`](/java/math/biginteger_mod.htm) 此方法返回一个 BigInteger，其值为 (this mod m)。 |
| 24 | [`BigInteger modInverse(BigInteger m)`](/java/math/biginteger_modinverse.htm) 此方法返回一个 BigInteger，其值为 (this^(-1) mod m)。 |
| 25 | [`BigInteger modPow(BigInteger exponent, BigInteger m)`](/java/math/biginteger_modpow.htm) 此方法返回一个 BigInteger，其值为（此^(指数)mod m）。 |
| 26 | [`BigInteger multiply(BigInteger val)`](/java/math/biginteger_multiply.htm) 此方法返回一个 BigInteger，其值为 (this * val)。 |
| 27 | [`BigInteger negate()`](/java/math/biginteger_negate.htm) 此方法返回一个 BigInteger，其值为 (-this)。 |
| 28 | [`BigInteger nextProbablePrime()`](/java/math/biginteger_nextprobableprime.htm) 此方法返回第一个大于此 BigInteger 的整数，该整数可能是素数。 |
| 29 | [`BigInteger not()`](/java/math/biginteger_not.htm) 此方法返回一个 BigInteger，其值为 (~this)。 |
| 30 | [`BigInteger or(BigInteger val)`](/java/math/biginteger_or.htm) 此方法返回一个 BigInteger，其值为 (this &#124; val)。 |
| 31 | [`BigInteger pow(int exponent)`](/java/math/biginteger_pow.htm) 此方法返回一个 BigInteger，其值为 (this^(exponent))。 |
| 32 | [`static BigInteger probablePrime(int bitLength, Random rnd)`](/java/math/biginteger_probableprime.htm) 此方法返回一个可能是素数的正 BigInteger，具有指定的位长度。 |
| 33 | [`BigInteger remainder(BigInteger val)`](/java/math/biginteger_remainder.htm) 此方法返回一个 BigInteger，其值为 (this % val)。 |
| 34 | [`BigInteger setBit(int n)`](/java/math/biginteger_setbit.htm) 此方法返回一个 BigInteger，其值等于具有指定位设置的此 BigInteger。 |
| 35 | [`BigInteger shiftLeft(int n)`](/java/math/biginteger_shiftleft.htm) 此方法返回一个 BigInteger，其值为 (this << n)。 |
| 36 | [`BigInteger shiftRight(int n)`](/java/math/biginteger_shiftright.htm) 此方法返回一个 BigInteger，其值为 (this >> n)。 |
| 37 | [`int signum()`](/java/math/biginteger_signum.htm) 此方法返回此 BigInteger 的符号函数。 |
| 38 | [`BigInteger subtract(BigInteger val)`](/java/math/biginteger_subtract.htm) 此方法返回一个 BigInteger，其值为 (this - val)。 |
| 39 | [`boolean testBit(int n)`](/java/math/biginteger_testbit.htm) 当且仅当设置了指定位时，此方法返回 true。 |
| 40 | [`byte[] toByteArray()`](/java/math/biginteger_tobytearray.htm) 此方法返回一个字节数组，其中包含此 BigInteger 的补码表示形式。 |
| 41 | [`String toString()`](/java/math/biginteger_tostring.htm) 此方法返回此 BigInteger 的十进制字符串表示形式。 |
| 42 | [`String toString(int radix)`](/java/math/biginteger_tostring_radix.htm) 此方法返回给定基数中此 BigInteger 的字符串表示形式。 |
| 43 | [`static BigInteger valueOf(long val)`](/java/math/biginteger_valueof.htm) 此方法返回一个 BigInteger，其值等于指定的 long 值。 |
| 44 | [`BigInteger xor(BigInteger val)`](/java/math/biginteger_xor.htm) 此方法返回一个 BigInteger，其值为 (this ^ val)。 |