# Arduino - 数学库

* * *

Arduino 数学库 (math.h) 包含许多用于操作浮点数的有用数学函数。

## 库宏

以下是头文件 math.h 中定义的宏 -

 **| 宏 | 价值 | 描述 |
| 我 | 2.7182818284590452354 | 常数 e。 |
| M_LOG2E | 1.4426950408889634074/* log_2 e */ | e 以 2 为底的对数 |
| M_1_PI | 0.31830988618379067154/* 1/圆周率 */ | 常数 1/pi |
| M_2_PI | 0.63661977236758134308/* 2/圆周率 */ | 常数 2/pi |
| M_2_SQRTPI | 1.12837916709551257390/* 2/sqrt(pi) */ | 常数 2/sqrt(pi) |
| M_LN10 | 2.30258509299404568402/* 日志_e 10 */ | 10 的自然对数 |
| M_液氮2 | 0.69314718055994530942/* 日志_e 2 */ | 2 的自然对数 |
| M_LOG10E | 0.43429448190325182765/* log_10e */ | e 以 10 为底的对数 |
| M_PI | 3.14159265358979323846/* 圆周率 */ | 常数 pi |
| M_PI_2 | 3.3V1.57079632679489661923/* 圆周率/2 */ | 常数 pi/2 |
| M_PI_4 | 0.78539816339744830962/* 圆周率/4 */ | 常数 pi/4 |
| M_SQRT1_2 | 0.70710678118654752440/* 1/sqrt(2) */ | 常数 1/sqrt(2) |
| M_SQRT2 | 1.41421356237309504880/* 开方(2) */ | 2 的平方根 |
| 阿科斯夫 | - | acos() 函数的别名 |
| 阿辛夫 | - | asin() 函数的别名 |
| 阿坦2f | - | atan2() 函数的别名 |
| CBRTF | - | cbrt() 函数的别名 |
| 天花板 | - | ceil() 函数的别名 |
| 复制签名 | - | copysign() 函数的别名 |
| 科什夫 | - | cosh() 函数的别名 |
| 经验值 | - | exp() 函数的别名 |
| 晶圆厂 | - | fabs() 函数的别名 |
| 弗迪姆夫 | - | fdim() 函数的别名 |
| 楼层 | - | Floor() 函数的别名 |
| 最大f | - | fmax() 函数的别名 |
| 最小频率 | - | fmin() 函数的别名 |
| 调频函数 | - | fmod() 函数的别名 |
| 弗雷普夫 | - | frexp() 函数的别名 |
| 假设 | - | hypert() 函数的别名 |
| 无穷 | - | 无穷大常数 |
| 无限 | - | isfinite() 函数的别名 |
| 伊西夫 | - | isinf() 函数的别名 |
| 伊斯南夫 | - | isnan() 函数的别名 |
| LDEXPF | - | ldexp() 函数的别名 |
| 对数10f | - | log10() 函数的别名 |
| 对数 | - | log() 函数的别名 |
| 林特夫 | - | lrint() 函数的别名 |
| 圆角 | - | lround() 函数的别名 |**  **## 库函数

**以下函数在头文件math.h**中定义-

| 编号 | 库功能及说明 |
| 1 | **双 acos（双 __x）**acos() 函数计算 __x 的反余弦主值。返回值的范围是 [0, pi] 弧度。如果参数不在 [-1, +1] 范围内，则会发生域错误。 |
| 2 | **双阿辛 (双 __x)**asin() 函数计算 __x 的反正弦主值。返回值的范围为 [-pi/2, pi/2] 弧度。如果参数不在 [-1, +1] 范围内，则会发生域错误。 |
| 3 | **双阿坦（双 __x）**atan() 函数计算 __x 的反正切主值。返回值的范围为 [-pi/2, pi/2] 弧度。 |
| 4 | **双 atan2（双 __y，双 __x）**The atan2() function computes the principal value of the arc tangent of __y / __x, using the signs of both arguments to determine the quadrant of the return value. The returned value is in the range [-pi, +pi] radians. |
| 5 | **double cbrt (double __x)**The cbrt() function returns the cube root of __x. |
| 6 | **double ceil (double __x)**The ceil() function returns the smallest integral value greater than or equal to __x, expressed as a floating-point number. |
| 7 | **static double copysign (double __x, double __y)**The copysign() function returns __x but with the sign of __y. They work even if __x or __y are NaN or zero. |
| 8 | **double cos(double __x)**The cos() function returns the cosine of __x, measured in radians. |
| 9 | **double cosh (double __x)**The cosh() function returns the hyperbolic cosine of __x. |
| 10 | **double exp (double __x)**The exp() function returns the exponential value of __x. |
| 11 | **double fabs (double __x)**The fabs() function computes the absolute value of a floating-point number __x. |
| 12 | **double fdim (double __x, double __y)**The fdim() function returns max(__x - __y, 0). If __x or __y or both are NaN, NaN is returned. |
| 13 | **double floor (double __x)**The floor() function returns the largest integral value less than or equal to __x, expressed as a floating-point number. |
| 14 | **double fma (double __x, double __y, double __z)**The fma() function performs floating-point multiply-add. This is the operation (__x * __y) + __z, but the intermediate result is not rounded to the destination type. This can sometimes improve the precision of a calculation. |
| 15 | **double fmax (double __x, double __y)**The fmax() function returns the greater of the two values __x and __y. If an argument is NaN, the other argument is returned. If both the arguments are NaN, NaN is returned. |
| 16 | **double fmin (double __x, double __y)**The fmin() function returns the lesser of the two values __x and __y. If an argument is NaN, the other argument is returned. If both the arguments are NaN, NaN is returned. |
| 17 | **double fmod (double __x, double__y)**The function fmod() returns the floating-point remainder of __x / __y. |
| 18 | **double frexp (double __x, int * __pexp)**The frexp() function breaks a floating-point number into a normalized fraction and an integral power of 2\. It stores the integer in the int object pointed to by __pexp. If __x is a normal float point number, the frexp() function returns the value v, such that v has a magnitude in the interval [1/2, 1) or zero, and __x equals v times 2 raised to the power __pexp. If __x is zero, both parts of the result are zero. If __x is not a finite number, the frexp() returns __x as is and stores 0 by __pexp.**Note** − This implementation permits a zero pointer as a directive to skip a storing the exponent. |
| 19 | **double hypot (double __x, double__y)**The hypot() function returns sqrt(__x*__x + __y*__y). This is the length of the hypotenuse of a right triangle with sides of length __x and __y, or the distance of the point (__x, __y) from the origin. Using this function instead of the direct formula is wise, since the error is much smaller. No underflow with small __x and __y. No overflow if result is in range. |
| 20 | **static int isfinite (double __x)**The isfinite() function returns a nonzero value if __x is finite: not plus or minus infinity, and not **NaN**. |
| 21 | **int isinf (double __x)**The function isinf() returns 1 if the argument __x is positive infinity, -1 if __x is negative infinity, and 0 otherwise.**Note** − The GCC 4.3 can replace this function with inline code that returns the 1 value for both infinities (gcc bug #35509). |
| 22 | **int isnan (double __x)**The function isnan() returns 1 if the argument __x represents a "not-a-number" (**NaN**) object, otherwise 0. |
| 23 | **double ldexp (double __x, int __exp )**The ldexp() function multiplies a floating-point number by an integral power of 2\. It returns the value of __x times 2 raised to the power __exp. |
| 24 | **double log (double __x)**The log() function returns the natural logarithm of argument __x. |
| 25 | **double log10(double __x)**The log10() function returns the logarithm of argument __x to base 10. |
| 26 | **long lrint (double __x)**The lrint() function rounds __x to the nearest integer, rounding the halfway cases to the even integer direction. (That is both 1.5 and 2.5 values are rounded to 2). This function is similar to rint() function, but it differs in type of return value and in that an overflow is possible.**Returns**The rounded long integer value. If __x is not a finite number or an overflow, this realization returns the LONG_MIN value (0x80000000). |
| 27 | **long lround (double __x)**The lround() function rounds __x to the nearest integer, but rounds halfway cases away from zero (instead of to the nearest even integer). This function is similar to round() function, but it differs in type of return value and in that an overflow is possible.**Returns**The rounded long integer value. If __x is not a finite number or an overflow was, this realization returns the LONG_MIN value (0x80000000). |
| 28 | **double modf (double __x, double * __iptr )**The modf() function breaks the argument __x into integral and fractional parts, each of which has the same sign as the argument. It stores the integral part as a double in the object pointed to by __iptr.The modf() function returns the signed fractional part of __x.**Note** − This implementation skips writing by zero pointer. However, the GCC 4.3 can replace this function with inline code that does not permit to use NULL address for the avoiding of storing. |
| 29 | **float modff (float __x, float * __iptr)**The alias for modf(). |
| 30 | **double pow (double __x, double __y)**The function pow() returns the value of __x to the exponent __y. |
| 31 | **double round (double __x)**The round() function rounds __x to the nearest integer, but rounds halfway cases away from zero (instead of to the nearest even integer). Overflow is impossible.**Returns**The rounded value. If __x is an integral or infinite, __x itself is returned. If __x is **NaN**, then **NaN** is returned. |
| 32 | **int signbit (double __x)**The signbit() function returns a nonzero value if the value of __x has its sign bit set. This is not the same as `__x < 0.0', because IEEE 754 floating point allows zero to be signed. The comparison `-0.0 < 0.0' is false, but `signbit (-0.0)' will return a nonzero value. |
| 33 | **double sin (double __x)**The sin() function returns the sine of __x, measured in radians. |
| 34 | **double sinh (double __x)**The sinh() function returns the hyperbolic sine of __x. |
| 35 | **double sqrt (double __x)**The sqrt() function returns the non-negative square root of __x. |
| 36 | **double square (double __x)**The function square() returns __x * __x.**Note** − This function does not belong to the C standard definition. |
| 37 | **double tan (double __x)**The tan() function returns the tangent of __x, measured in radians. |
| 38 | **double tanh ( double __x)**The tanh() function returns the hyperbolic tangent of __x. |
| 39 | **double trunc (double __x)**The trunc() function rounds __x to the nearest integer not larger in absolute value. |

## 例子

以下示例展示了如何使用最常见的 math.h 库函数 -

```
double double__x = 45.45 ;
double double__y = 30.20 ;

void setup() {
   Serial.begin(9600);
   Serial.print("cos num = ");
   Serial.println (cos (double__x) ); // returns cosine of x
   Serial.print("absolute value of num = ");
   Serial.println (fabs (double__x) ); // absolute value of a float
   Serial.print("floating point modulo = ");
   Serial.println (fmod (double__x, double__y)); // floating point modulo
   Serial.print("sine of num = ");
   Serial.println (sin (double__x) ) ;// returns sine of x
   Serial.print("square root of num : ");
   Serial.println ( sqrt (double__x) );// returns square root of x
   Serial.print("tangent of num : ");
   Serial.println ( tan (double__x) ); // returns tangent of x
   Serial.print("exponential value of num : ");
   Serial.println ( exp (double__x) ); // function returns the exponential value of x.
   Serial.print("cos num : ");

   Serial.println (atan (double__x) ); // arc tangent of x
   Serial.print("tangent of num : ");
   Serial.println (atan2 (double__y, double__x) );// arc tangent of y/x
   Serial.print("arc tangent of num : ");
   Serial.println (log (double__x) ) ; // natural logarithm of x
   Serial.print("cos num : ");
   Serial.println ( log10 (double__x)); // logarithm of x to base 10.
   Serial.print("logarithm of num to base 10 : ");
   Serial.println (pow (double__x, double__y) );// x to power of y
   Serial.print("power of num : ");
   Serial.println (square (double__x)); // square of x
}

void loop() {

}

```

### 结果

```
cos num = 0.10
absolute value of num = 45.45
floating point modulo =15.25
sine of num = 0.99
square root of num : 6.74
tangent of num : 9.67
exponential value of num : ovf
cos num : 1.55
tangent of num : 0.59
arc tangent of num : 3.82
cos num : 1.66
logarithm of num to base 10 : inf
power of num : 2065.70

```**