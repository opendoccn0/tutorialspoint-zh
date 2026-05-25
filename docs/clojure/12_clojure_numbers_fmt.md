# Clojure - 数字

Clojure 中的`Numbers`数据类型派生自 Java 类。

Clojure 支持整数和浮点数。

*   整数是不包含分数的值。
*   浮点数是包含小数部分的十进制值。

以下是 Clojure 中数字的示例。

```clojure
(def x 5)
(def y 5.25)
```

其中`x`是`Integer`类型，`y`是`float`类型。

在 Java 中，以下类附加到 Clojure 中定义的数字。

![数字](img/9c5d2fac8fb2762ce8cc75bd4122aadf.png)

要实际查看 Clojure 中的数字是从 Java 类派生的，请使用以下程序查看使用`def`命令时分配的数字类型。

## 例子

[现场演示](http://tpcg.io/UGIMPS)

```clojure
(ns clojure.examples.hello
   (:gen-class))

;; This program displays Hello World
(defn Example []
   (def x 5)
   (def y 5.25)
   (println (type x))
   (println (type y)))
(Example)
```

`type`命令用于输出与分配给变量的值关联的类。

## 输出

上面的代码将产生以下输出。

```
Java.lang.long
Java.lang.double
```

## 数字测试

以下测试函数可用于数字。

| 编号 | 函数和描述 |
| :--- | :--- |
| 1 | [`zero?`](/clojure/clojure_zero.htm) 如果数字为零则返回 true，否则返回 false。 |
| 2 | [`pos?`](/clojure/clojure_pos.htm) 如果 number 大于零，则返回 true，否则返回 false。 |
| 3 | [`neg?`](/clojure/clojure_neg.htm) 如果 number 小于零，则返回 true，否则返回 false。 |
| 4 | [`even?`](/clojure/clojure_even.htm) 如果数字是偶数，则返回 true；如果数字不是整数，则抛出异常。 |
| 5 | [`odd?`](/clojure/clojure_odd.htm) 如果数字是奇数，则返回 true；如果数字不是整数，则抛出异常。 |
| 6 | [`number?`](/clojure/clojure_number.htm) 如果数字确实是数字，则返回 true。 |
| 7 | [`integer?`](/clojure/clojure_integer.htm) 如果数字是整数，则返回 true。 |
| 8 | [`float?`](/clojure/clojure_float.htm) 如果数字是浮点数，则返回 true。 |