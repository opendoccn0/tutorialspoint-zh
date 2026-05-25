# Clojure - 决策

***

**决策结构**要求程序员指定一个或多个要由程序评估或测试的条件，以及如果条件被确定为真则要执行的一条或多条语句，以及可选的如果条件成立则要执行的其他语句。条件被确定为假。

| 序号 | 方法与说明 |
| --- | --- |
| 1 | [`if`语句](/clojure/clojure_if_statement.htm)在 Clojure 中，条件是一个表达式，用于评估其为 true 或 false。如果`if`条件为真，则将执行语句#1，否则将执行语句#2。 |
| 2 | [`if-do`表达式](/clojure/clojure_if_do_expression.htm)Clojure 中的`if-do`表达式用于允许为`if`语句的每个分支执行多个表达式。 |
| 3 | [嵌套`if`语句](/clojure/clojure_nested_if_statement.htm)多个`if`语句相互嵌入。 |
| 4 | [`case`语句](/clojure/clojure_case_statement.htm)Clojure 提供的`case`语句类似于Java 编程语言中的`switch`语句。 |
| 5 | [`cond`语句](/clojure/clojure_cond_statement.htm)Clojure 提供了另一种评估语句，称为`cond`语句。该语句采用一组测试/表达式对。 |