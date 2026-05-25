# Clojure - 宏

* * *

在任何语言中，**宏都**用于生成内联代码。Clojure 也不例外，它为开发人员提供了简单的宏工具。宏用于编写代码生成例程，这为开发人员提供了一种根据开发人员的需求定制语言的强大方法。

以下是可用于宏的方法。

## 定义宏

该函数用于定义您的宏。该宏将具有宏名称、参数列表和宏主体。

### 句法

以下是语法。

```
(defmacro name [params*] body)

```

**参数**- 'name' 是宏的名称。“params”是分配给宏的参数。“body”是宏的主体。

**返回值**- 无。

### 例子

以下程序显示了如何使用它的示例。

[*现场演示*](http://tpcg.io/T5LigW) *```
(ns clojure.examples.example
   (:gen-class))
(defn Example []
   (defmacro Simple []
      (println "Hello"))
   (macroexpand '(Simple)))
(Example)

```

### 输出

上述程序产生以下输出。

```
Hello

```

从上面的程序中，您可以看到宏“Simple”内联扩展为“println”“Hello”。宏与函数类似，唯一的区别是在宏的情况下对表单的参数进行求值。

## 宏观展开

这用于扩展宏并将代码内联放置在程序中。

### 句法

以下是语法。

```
(macroexpand macroname)

```

**参数**- 'macroname' 是需要扩展的宏的名称。

**返回值**- 扩展的宏。

### 例子

以下程序显示了如何使用它的示例。

[*现场演示*](http://tpcg.io/oKVeU1) *```
(ns clojure.examples.example
   (:gen-class))
(defn Example []
   (defmacro Simple []
      (println "Hello"))
   (macroexpand '(Simple)))
(Example)

```

### 输出

上述程序产生以下输出。

```
Hello

```

## 带参数的宏

宏也可用于接收参数。该宏可以接受任意数量的参数。以下示例展示了如何使用参数。

### 例子

[*现场演示*](http://tpcg.io/iHshUX) *```
(ns clojure.examples.example
   (:gen-class))
(defn Example []
   (defmacro Simple [arg]
      (list 2 arg))
   (println (macroexpand '(Simple 2))))
(Example)

```

上面的示例在 Simple 宏中放置一个参数，然后使用该参数将参数值添加到列表中。

### 输出

上述程序产生以下输出。

```
(2 2)

```***