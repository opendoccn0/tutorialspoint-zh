# Clojure - 日期和时间

* * *

由于 Clojure 框架派生自 Java 类，因此可以在 Clojure 中使用 Java 中提供的日期时间类。类**日期**表示特定的时刻，精度为毫秒。

以下是日期时间类可用的方法。

## java.util.Date

这用于在 Clojure 中创建日期对象。

### 句法

以下是语法。

```
java.util.Date.

```

**参数**- 无。

**返回值**- 分配一个 Date 对象并初始化它，以便它表示分配它的时间，测量到最接近的毫秒。

### 例子

以下程序显示了如何使用它的示例。

[*现场演示*](http://tpcg.io/XOloeU) *```
(ns example)
(defn Example []
   (def date (.toString (java.util.Date.)))
   (println date))
(Example)

```

### 输出

上述程序产生以下输出。这将取决于运行程序的系统上的当前日期和时间。

```
Tue Mar 01 06:11:17 UTC 2016

```

## java.text.SimpleDateFormat

这用于格式化日期输出。

### 句法

以下是语法。

```
(java.text.SimpleDateFormat. format dt)

```

**参数**- 'format' 是格式化日期时使用的格式。“dt”是需要格式化的日期。

**返回值**- 格式化的日期输出。

### 例子

以下程序显示了如何使用它的示例。

[*现场演示*](http://tpcg.io/tmpaTU) *```
(ns example)
(defn Example []
   (def date (.format (java.text.SimpleDateFormat. "MM/dd/yyyy") (new java.util.Date)))
   (println date))
(Example)

```

### 输出

上述程序产生以下输出。这将取决于运行程序的系统上的当前日期和时间。

```
03/01/2016

```

## 获取时间

返回此 Date 对象表示的自 1970 年 1 月 1 日 00:00:00 GMT 以来的毫秒数。

### 句法

以下是语法。

```
(.getTime)

```

**参数**- 无。

**返回值**- 此日期表示的自 1970 年 1 月 1 日 00:00:00 GMT 以来的毫秒数。

### 例子

以下程序显示了如何使用它的示例。

[*现场演示*](http://tpcg.io/LaYwPw) *```
(ns example)
(import java.util.Date)
(defn Example []
   (def date (.getTime (java.util.Date.)))
   (println date))
(Example)

```

### 输出

上述程序产生以下输出。这将取决于运行程序的系统上的当前日期和时间。

```
1456812778160

```***