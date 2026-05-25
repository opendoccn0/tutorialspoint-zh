# Clojure - 列表

`列表`是一种用于存储数据项集合的结构。在 Clojure 中，`List`实现了`ISeq`接口。列表是在 Clojure 中使用`list`函数创建的。

## 例子

以下是在 Clojure 中创建数字列表的示例。

[现场演示](http://tpcg.io/g3dvcz)

```clojure
(ns clojure.examples.example
   (:gen-class))
(defn example []
   (println (list 1 2 3 4)))
(example)
```

## 输出

上面的代码产生以下输出。

```
(1 2 3 4)
```

以下是在 Clojure 中创建字符列表的示例。

[现场演示](http://tpcg.io/V24kj6)

```clojure
(ns clojure.examples.example
   (:gen-class))
(defn example []
   (println (list 'a 'b 'c 'd)))
(example)
```

上面的代码产生以下输出。

```
(a b c d)
```

以下是 Clojure 中可用的方法列表。

| 序号 | 列表和说明 |
| :--- | :--- |
| 1 | [列表*](/clojure/clojure_list.htm)创建一个新列表，其中包含添加到其余项目之前的项目，其中最后一个将被视为序列。 |
| 2 | [第一的](/clojure/clojure_lists_first.htm)该函数返回列表中的第一项。 |
| 3 | [第n个](/clojure/clojure_lists_nth.htm)此函数返回列表中第“n”个位置的项目。 |
| 4 | [缺点](/clojure/clojure_lists_cons.htm)返回一个新列表，其中一个元素被添加到列表的开头。 |
| 5 | [连杰](/clojure/clojure_lists_conj.htm)返回一个新列表，其中列表位于开头，要追加的元素位于末尾。 |
| 6 | [休息](/clojure/clojure_lists_rest.htm)返回列表中第一个项目之后的剩余项目。 |