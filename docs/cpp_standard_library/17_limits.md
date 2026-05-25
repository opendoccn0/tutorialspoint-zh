# C++ 库 - <限制>

* * *

## 介绍

它是一种数字限制类型，提供有关库编译的特定平台中算术类型（整型或浮点型）属性的信息。

## 宣言

以下是 std::numeric_limits 的声明。

```
template <class T> numeric_limits; 

```

### C++11

```
template <class T> numeric_limits; 

```

## 参数

**T** - 它是一种类。

## 例子

在下面的 std::numeric_limits 示例中。

[*现场演示*](http://tpcg.io/9wACA4) *```
#include <limits>
#include <iostream>

int main() {
   std::cout << "type\tlowest type\thighest type\n";
   std::cout << "int\t"
      << std::numeric_limits<int>::lowest() << '\t'
      << std::numeric_limits<int>::max() << '\n';
   std::cout << "float\t"
      << std::numeric_limits<float>::lowest() << '\t'
      << std::numeric_limits<float>::max() << '\n';
   std::cout << "double\t"
      << std::numeric_limits<double>::lowest() << '\t'
      << std::numeric_limits<double>::max() << '\n';
}

```

示例输出应该是这样的 -

```
type	lowest type	highest type
int	-2147483648	2147483647
float	-3.40282e+38	3.40282e+38
double	-1.79769e+308	1.79769e+308

```

### 模板实例化

C++98 的基本算术类型应该是这样的 -

| 基本算术类型 |
| 整数类型 | `bool` |
| `char` |
| `wchar_t` |
| `signed char` |
| `short int` |
| `int` |
| `long int` |
| `unsigned char` |
| `unsigned short int` |
| `unsigned int` |
| `unsigned long int` |
| 浮点类型 | `float` |
| `double` |
| `long double` |

C++11 的基本算术类型应该是这样的 -

| 基本算术类型 |
| 整数类型 | `bool` |
| `char` |
| `char16_t` |
| `char32_t` |
| `wchar_t` |
| `signed char` |
| `short int` |
| `int` |
| `long int` |
| `long long int` |
| `unsigned char` |
| `unsigned short int` |
| `unsigned int` |
| `unsigned long int` |
| `unsigned long long int` |
| 浮点类型 | `float` |
| `double` |
| `long double` |

### 会员

| 成员 | 类型 | 财产 |
| <samp>is_specialized</samp> | `bool` | 它`true`适用于所有人（即那些<samp>数字限制</samp>是专门的）。以及`false`所有其他类型。 |
| <samp>分钟（）</samp> | <samp>时间</samp> | 它是最小有限值。对于具有非标准化的浮点类型（可变数量的指数位）：最小正标准化值。相当于<samp>CHAR_MIN</samp>,<samp>SCHAR_MIN</samp>,<samp>SHRT_MIN</samp>,<samp>INT_MIN</samp>,<samp>LONG_MIN</samp>,<samp>LLONG_MIN</samp>,<samp>FLT_MIN</samp>,<samp>BL_MIN</samp>,<samp>LDBL_MIN</samp>或`0`，取决于类型。 |
| <samp>最大限度（）</samp> | <samp>时间</samp> | 它是最大有限值。相当于<samp>字符最大值</samp>,<samp>SCHAR_MAX</samp>,<samp>UCHAR_MAX</samp>,<samp>SHRT_MAX</samp>,<samp>USHRT_MAX</samp>,<samp>INT_MAX</samp>,<samp>UINT_MAX</samp>,<samp>长_最大</samp>,<samp>ULONG_MAX</samp>,<samp>LLONG_MAX</samp>,<samp>ULLONG_MAX</samp>,<samp>UINT_LEAST16_MAX</samp>,<samp>UINT_LEAST32_MAX</samp>,<samp>最大FLT</samp>,<samp>最大DBL_MAX</samp>或者<samp>LDBL_MAX</samp>，取决于类型。 |
| <samp>最低（）</samp> | <samp>时间</samp> | 它是最小有限值。（自 C++11 起）对于整数类型：与<samp>分钟（）</samp>。对于浮点类型：取决于实现；一般来说，负数<samp>最大限度（）</samp>。 |
| <samp>数字</samp> | <samp>整数</samp> | 它适用于整数类型：表示形式中非符号位（基数）的数量`。`对于浮点类型：尾数中的位数（以`基数`为基数）（相当于<samp>FLT_MANT_DIG</samp>,<samp>DBL_MANT_DIG</samp>或者<samp>LDBL_MANT_DIG</samp>）。 |
| <samp>数字10</samp> | `int` | 它是可以不改变地表示的数字位数（以十进制为基数）。相当于<samp>FLT_DIG</samp>,<samp>DBL_DIG</samp>或者<samp>LDBL_DIG</samp>对于浮动类型。 |
| <samp>最大位数10</samp> | `int` | 它是一些数字（以十进制为基础），需要确保不同的值始终能够区分。 |
| <samp>有符号</samp> | `bool` | `true`如果类型有符号。 |
| <samp>是整数</samp> | `bool` | `true`如果类型是整数。 |
| <samp>是_精确的</samp> | `bool` | `true`如果类型使用精确的表示。 |
| <samp>基数</samp> | `int` | 它适用于整数类型：表示的基数。对于浮点类型：表示形式的指数的基数（相当于<samp>FLT_RADIX</samp>）。 |
| <samp>厄普西隆()</samp> | <samp>时间</samp> | 它是一个机器 epsilon（1 和可表示的大于 1 的最小值之间的差）。相当于<samp>FLT_EPSILON</samp>,<samp>DBL_EPSILON</samp>或者<samp>LDBL_EPSILON</samp>对于浮动类型。 |
| <samp>round_error()</samp> | <samp>时间</samp> | 它测量最大舍入误差。 |
| <samp>最小指数</samp> | `int` | 它是最小负整数值，`基数`提高后可`(min_exponent-1)`生成标准化浮点数。相当于<samp>FLT_MIN_EXP</samp>,<samp>DBL_MIN_EXP</samp>或者<samp>LDBL_MIN_EXP</samp>对于浮动类型。 |
| <samp>最小指数10</samp> | `int` | 它是一个最小负整数值，10 的该次方可以生成标准化浮点数。相当于<samp>FLT_MIN_10_EXP</samp>,<samp>DBL_MIN_10_EXP</samp>或者<samp>LDBL_MIN_10_EXP</samp>对于浮动类型。 |
| <samp>最大指数</samp> | `int` | 它是一个最大整数值，`基数`提高后可`(max_exponent-1)`生成可表示的有限浮点数。相当于<samp>FLT_MAX_EXP</samp>,<samp>DBL_MAX_EXP</samp>或者<samp>LDBL_MAX_EXP</samp>对于浮动类型。 |
| <samp>最大指数10</samp> | `int` | 它是一个最大整数值，10 的该次幂会生成一个标准化的有限浮点数。相当于<samp>FLT_MAX_10_EXP</samp>,<samp>DBL_MAX_10_EXP</samp>或者<samp>LDBL_MAX_10_EXP</samp>对于浮动类型。 |
| <samp>有无穷大</samp> | `bool` | `true`如果该类型具有正无穷大的表示。 |
| <samp>有_安静_NaN</samp> | `bool` | `true`如果该类型具有安静（非信号）“Not-a-Number”的表示。 |
| <samp>has_signaling_NaN</samp> | `bool` | `true`如果该类型具有信令“Not-a-Number”的表示。 |
| <samp>有分值</samp> | <samp>浮动分值样式</samp> | 它是非规格化值（具有可变数量的指数位的表示）。类型可以具有以下任何枚举值 -<samp>denorm_absent</samp>，如果它不允许非规范化值。<samp>denorm_present</samp>，如果它允许非规范化值。<samp>denorm_不确定</samp>，如果在编译时不确定。 |
| <samp>有分值损失</samp> | `bool` | `true`如果*准确性损失*被检测为非规范化损失，而不是不精确的结果。 |
| <samp>无穷（）</samp> | <samp>时间</samp> | 它代表正*无穷大*（如果可用）。 |
| <samp>安静的_NaN()</samp> | <samp>时间</samp> | 它代表*安静*（非信令）*“Not-a-Number”（*如果可用）。 |
| <samp>signalling_NaN()</samp> | <samp>时间</samp> | 它代表*信号“Not-a-Number”*（如果可用）。 |
| <samp>denorm_min()</samp> | <samp>时间</samp> | 最小正非规格化值。它适用于不允许非规范化值的类型：与 相同`min()`。 |
| <samp>is_iec559</samp> | `bool` | `true`如果类型符合 IEC-559 / IEEE-754 标准。IEC-559 类型始终具有<samp>有无穷大</samp>,<samp>有_安静_NaN</samp>和<samp>has_signaling_NaN</samp>设置为`true`；和<samp>无穷</samp>,<samp>安静的_NaN</samp>和<samp>信令_NaN</samp>返回一些非零值。 |
| <samp>有界</samp> | `bool` | `true`如果该类型表示的值集是有限的。 |
| <samp>是模</samp> | `bool` | `true`如果类型是模数。如果可以将两个正数相加并得到返回到第三个较小的数的结果，则该类型是*模数类型。* |
| <samp>陷阱</samp> | `bool` | `true`是否为该类型实现了陷阱。 |
| <samp>之前的微小性</samp> | `bool` | `true`如果在舍入之前检测到微小。 |
| <samp>圆形样式</samp> | <samp>浮动圆形样式</samp> | 这是一种圆角风格。类型可以具有以下任何枚举值 -<samp>向零舍入</samp>，如果它向零舍入。<samp>舍入到最近的</samp>，如果四舍五入到最接近的可表示值。<samp>向无穷大舍入</samp>，如果四舍五入到无穷大。<samp>向负无穷大舍入</samp>，如果它向负无穷大舍入。<samp>轮不确定</samp>，如果舍入样式在编译时无法确定。 |

对于上述所有非基本算术类型的类型，使用默认模板定义 -

### C++98

```
template <class T> class numeric_limits {
   public:
      static const bool is_specialized = false;
      static T min() throw();
      static T max() throw();
      static const int digits = 0;
      static const int digits10 = 0;
      static const bool is_signed = false;
      static const bool is_integer = false;
      static const bool is_exact = false;
      static const int radix = 0;
      static T epsilon() throw();
      static T round_error() throw();

      static const int min_exponent = 0;
      static const int min_exponent10 = 0;
      static const int max_exponent = 0;
      static const int max_exponent10 = 0;

      static const bool has_infinity = false;
      static const bool has_quiet_NaN = false;
      static const bool has_signaling_NaN = false;
      static const float_denorm_style has_denorm = denorm_absent;
      static const bool has_denorm_loss = false;
      static T infinity() throw();
      static T quiet_NaN() throw();
      static T signaling_NaN() throw();
      static T denorm_min() throw();

      static const bool is_iec559 = false;
      static const bool is_bounded = false;
      static const bool is_modulo = false;

      static const bool traps = false;
      static const bool tinyness_before = false;
      static const float_round_style round_style = round_toward_zero;
};

```

### C++11

```
template <class T> class numeric_limits {
   public:
      static constexpr bool is_specialized = false;
      static constexpr T min() noexcept { return T(); }
      static constexpr T max() noexcept { return T(); }
      static constexpr T lowest() noexcept { return T(); }
      static constexpr int digits = 0;
      static constexpr int digits10 = 0;
      static constexpr bool is_signed = false;
      static constexpr bool is_integer = false;
      static constexpr bool is_exact = false;
      static constexpr int radix = 0;
      static constexpr T epsilon() noexcept { return T(); }
      static constexpr T round_error() noexcept { return T(); }

      static constexpr int min_exponent = 0;
      static constexpr int min_exponent10 = 0;
      static constexpr int max_exponent = 0;
      static constexpr int max_exponent10 = 0;

      static constexpr bool has_infinity = false;
      static constexpr bool has_quiet_NaN = false;
      static constexpr bool has_signaling_NaN = false;
      static constexpr float_denorm_style has_denorm = denorm_absent;
      static constexpr bool has_denorm_loss = false;
      static constexpr T infinity() noexcept { return T(); }
      static constexpr T quiet_NaN() noexcept { return T(); }
      static constexpr T signaling_NaN() noexcept { return T(); }
      static constexpr T denorm_min() noexcept { return T(); }

      static constexpr bool is_iec559 = false;
      static constexpr bool is_bounded = false;
      static constexpr bool is_modulo = false;

      static constexpr bool traps = false;
      static constexpr bool tinyness_before = false;
};

```*