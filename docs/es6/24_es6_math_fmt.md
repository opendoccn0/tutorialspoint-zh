# ES6 - 数学

数学对象为您提供数学常量和函数的属性和方法。与其他全局对象不同，`Math`不是构造函数。`Math`的所有属性和方法都是静态的，可以将`Math`作为对象来调用，而无需创建它。

## 数学属性

以下是所有数学属性及其描述的列表。

| 先生编号 | 属性及描述 |
| --- | --- |
| 1 | [`E`](/es6/es6_math_property_e.htm)欧拉常数和自然对数的底，大约为 2.718 |
| 2 | [`LN2`](/es6/es6_math_property_ln2.htm)2 的自然对数，约为 0.693 |
| 3 | [`LN10`](/es6/es6_math_property_ln10.htm)10 的自然对数，约为 2.302 |
| 4 | [`LOG2E`](/es6/es6_math_property_log2e.htm)E 以 2 为底的对数，约为 1.442 |
| 5 | [`LOG10E`](/es6/es6_math_property_log10e.htm)E 以 10 为底的对数，约为 0.434 |
| 6 | [`PI`](/es6/es6_math_property_pi.htm)圆的周长与其直径的比率，大约为 3.14159 |
| 7 | [`SQRT1_2`](/es6/es6_math_property_sqrt1by2.htm)1/2 的平方根；等价地，1 除以 2 的平方根，大约为 0.707 |
| 8 | [`SQRT2`](/es6/es6_math_property_sqrt2.htm)2 的平方根，约为 1.414 |

## 指数函数

基本的指数函数是`Math.pow()`，还有平方根、立方根和 e 幂的便捷函数，如下表所示。

| 先生编号 | 功能说明 |
| --- | --- |
| 1 | [`Math.pow(x, y)`](/es6/es6_math_function_pow.htm)返回`x`的`y`次方 |
| 2 | [`Math.sqrt(x)`](/es6/es6_math_function_sqrt.htm)返回数字`x`的平方根 |
| 3 | [`Math.cbrt(x)`](/es6/es6_math_function_cbrt.htm)此方法返回数字`x`的立方根 |
| 4 | [`Math.exp(x)`](/es6/es6_math_function_exp.htm)相当于`Math.pow(Math.E, x)` |
| 5 | [`Math.expm1(x)`](/es6/es6_math_function_expm1.htm)相当于`Math.exp(x) – 1` |
| 6 | [`Math.hypot(x1, x2,...)`](/es6/es6_math_function_hypot.htm)返回参数总和的平方根 |

## 对数函数

基本的自然对数函数是`Math.log()`。在 JavaScript 中，“log”的意思是“自然对数”。为了方便起见，ES6 引入了`Math.log10`。

| 先生编号 | 功能说明 |
| --- | --- |
| 1 | [`Math.log(x)`](/es6/es6_math_log_x.htm)`x`的自然对数 |
| 2 | [`Math.log10(x)`](/es6/es6_math_log10_x.htm)`x`以 10 为底的对数 |
| 3 | [`Math.log2(x)`](/es6/es6_math_log2_x.htm)`x`以 2 为底的对数 |
| 4 | [`Math.log1p(x)`](/es6/es6_math_log1_px.htm)`1 + x`的自然对数 |

## 杂项代数函数

以下是各种代数函数及其描述的列表。

| 先生编号 | 功能说明 |
| --- | --- |
| 1 | [`Math.abs(x)`](/es6/es6_math_abs.htm)`x`的绝对值 |
| 2 | [`Math.sign(x)`](/es6/es6_math_sign.htm)`x`的符号：若`x`为负数，则为–1；如果`x`为正，则为 1；如果`x`为 0, 0 |
| 3 | [`Math.ceil(x)`](/es6/es6_math_celi.htm)`x`的上限：大于或等于`x`的最小整数 |
| 4 | [`Math.floor(x)`](/es6/es6_math_floor.htm)`x`的下限：小于或等于`x`的最大整数 |
| 5 | [`Math.trunc(x)`](/es6/es6_math_trunc.htm)`x`的整数部分（所有小数位均被删除） |
| 6 | [`Math.round(x)`](/es6/es6_math_round.htm)`x`四舍五入到最接近的整数 |
| 7 | [`Math.min(x1, x2,...)`](/es6/es6_math_min.htm)返回最小参数 |
| 8 | [`Math.max((x1, x2,...)`](/es6/es6_math_max.htm)返回最小参数 |

## 三角函数

数学库中的所有三角函数都以弧度而非度数进行运算。

| 先生编号 | 功能说明 |
| --- | --- |
| 1 | [`Math.sin(x)`](/es6/es6_math_sin_x.htm)`x`弧度的正弦 |
| 2 | [`Math.cos(x)`](/es6/es6_math_cos_x.htm)`x`弧度的余弦 |
| 3 | [`Math.tan(x)`](/es6/es6_math_tan_x.htm)`x`弧度的正切值 |
| 4 | [`Math.asin(x)`](/es6/es6_math_asin_x.htm)`x`的反正弦（反正弦）（结果以弧度表示） |
| 5 | [`Math.acos(x)`](/es6/es6_math_acos_x.htm)`x`的反余弦 (arccos)（结果以弧度表示） |
| 6 | [`Math.atan(x)`](/es6/es6_math_atan_x.htm)`x`的反正切（反正切）（结果以弧度表示） |
| 7 | [`Math.atan2(y, x0)`](/es6/es6_math_atan_2.htm)从 x 轴到点 (x, y) 的逆时针角度（以弧度为单位） |

## `Math.random()`

`Math.random()`函数返回 0（含）和 1（不含）之间的伪随机数。

### 示例：伪随机数生成 (PRNG)

```
var value1 = Math.random();
console.log("First Test Value : " + value1 );

var value2 = Math.random();
console.log("Second Test Value : " + value2 );

var value3 = Math.random();
console.log("Third Test Value : " + value3 );

var value4 = Math.random();
console.log("Fourth Test Value : " + value4 );
```

### 输出

```
First Test Value : 0.5782922627404332
Second Test Value : 0.5624510529451072
Third Test Value : 0.9336334094405174
Fourth Test Value : 0.4002739654388279
```