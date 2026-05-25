# Clojure - 循环

到目前为止，我们已经看到了以顺序方式一个接一个地执行的语句。此外，Clojure 中还提供了语句来更改程序逻辑中的控制流。然后它们被分类为我们将详细看到的控制语句流。

| 序号 | 循环和描述 |
| --- | --- |
| 1 | [`while` 语句](/clojure/clojure_while_statement.htm)的执行方式是首先评估条件表达式（布尔值），如果结果为 true，则执行 `while` 循环中的语句。 |
| 2 | [`doseq` 语句](/clojure/clojure_doseq_statement.htm)类似于许多其他编程语言中的 `foreach` 语句。`doseq` 语句主要用于迭代序列。 |
| 3 | [`dotimes` 语句](/clojure/clojure_dotimes_statement.htm)用于执行语句 “x” 次。 |
| 4 | [`loop` 语句](/clojure/clojure_loop_statement.htm)特殊形式不像 `for` 循环。`loop` 的用法与 `let` 绑定相同。然而，`loop` 设置了一个递归点。 |