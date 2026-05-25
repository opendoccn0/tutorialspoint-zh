# Dart 编程 - 数字

Dart 数字可分为：

*   `int` - 任意大小的整数。`int` 数据类型用于表示整数。
*   `double` - 64 位（双精度）浮点数，由 IEEE 754 标准指定。`double` 数据类型用于表示小数。

`num` 类型由 `int` 和 `double` 类型继承。Dart 核心库允许对数值进行多种操作。

声明数字的语法如下：

```
int var_name;      // declares an integer variable 
double var_name;   // declares a double variable 
```

### 例子

```
void main() {
   // declare an integer
   int num1 = 10;             

   // declare a double value
   double num2 = 10.50;  

   // print the values
   print(num1);
   print(num2);
}
```

它将产生以下输出：

```
10
10.5
```

**注意** - 如果将小数值分配给整数变量，`Dart VM` 将引发异常。

## 解析

`num.parse()` 静态函数允许将包含数字文字的字符串解析为数字。下图演示了相同的内容：

[*现场演示*](http://tpcg.io/YNj1Ab)

```
void main() { 
   print(num.parse('12')); 
   print(num.parse('10.91')); 
}
```

上面的代码将产生以下输出：

```
12
10.91
```

如果传递数字以外的任何值，解析函数将抛出 `FormatException`。以下代码显示如何将字母数字值传递给 `parse()` 函数。

### 例子

[*现场演示*](http://tpcg.io/bhFxTe)

```
void main() { 
   print(num.parse('12A')); 
   print(num.parse('AAAA')); 
}
```

上面的代码将产生以下输出：

```
Unhandled exception: 
FormatException: 12A 
#0 num.parse (dart:core/num.dart:446) 
#1 main (file:///D:/Demos/numbers.dart:4:13) 
#2 _startIsolate.<anonymous closure> (dart:isolatepatch/isolate_patch.dart:261) 
#3 _RawReceivePortImpl._handleMessage (dart:isolatepatch/isolate_patch.dart:148)
```

## 数字属性

下表列出了 Dart 数字支持的属性。

| 序号 | 属性及描述 |
| --- | --- |
| 1 | `hashCode` 返回数值的哈希码。 |
| 2 | `isFinite` 如果数字有限则为真；否则为假。 |
| 3 | `isInfinite` 如果数字为正无穷大或负无穷大，则为 True；否则为假。 |
| 4 | `isNaN` 如果数字是双精度 NaN 值，则为 True；否则为假。 |
| 5 | `isNegative` 如果数字为负则为 True；否则为假。 |
| 6 | `sign` 根据数字的符号和数值返回负一、零或加一。 |
| 7 | `isEven` 如果数字是偶数，则返回 true。 |
| 8 | `isOdd` 如果数字是奇数，则返回 true。 |

## 数字方法

下面列出了数字支持的常用方法：

| 序号 | 方法及说明 |
| --- | --- |
| 1 | `abs()` 返回数字的绝对值。 |
| 2 | `ceil()` 返回不小于数字的最小整数。 |
| 3 | `compareTo()` 将此与其他数字进行比较。 |
| 4 | `floor()` 返回不大于当前数字的最大整数。 |
| 5 | `remainder()` 返回两个数字相除后的截断余数。 |
| 6 | `round()` 返回最接近当前数字的整数。 |
| 7 | `toDouble()` 返回该数字的双精度值。 |
| 8 | `toInt()` 返回该数字的等效整数。 |
| 9 | `toString()` 返回数字的字符串等效表示形式。 |
| 10 | `truncate()` 丢弃任何小数位后返回一个整数。 |