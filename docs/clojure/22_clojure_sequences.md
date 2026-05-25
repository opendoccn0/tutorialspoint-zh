# Clojure - 序列

* * *

**序列是在****“seq”**命令的帮助下创建的。以下是序列创建的简单示例。

[*现场演示*](http://tpcg.io/x89Hyj) *```
(ns clojure.examples.example
   (:gen-class))

;; This program displays Hello World
(defn Example []
   (println (seq [1 2 3])))
(Example)

```

上述程序产生以下输出。

```
(1 2 3)

```

以下是可用于序列的各种方法。

| 先生。 | 方法与说明 |
| 1 | [缺点](/clojure/clojure_sequences_cons.htm)返回一个新序列，其中“x”是第一个元素，“seq”是其余元素。 |
| 2 | [连杰](/clojure/clojure_sequences_conj.htm)返回一个新序列，其中“x”是添加到序列末尾的元素。 |
| 3 | [连接](/clojure/clojure_sequences_concat.htm)这用于将两个序列连接在一起。 |
| 4 | [清楚的](/clojure/clojure_sequences_distinct.htm)用于仅确保将不同的元素添加到序列中。 |
| 5 | [撤销](/clojure/clojure_sequences_reverse.htm)反转序列中的元素。 |
| 6 | [第一的](/clojure/clojure_sequences_first.htm)返回序列的第一个元素。 |
| 7 | [最后的](/clojure/clojure_sequences_last.htm)返回序列的最后一个元素。 |
| 8 | [休息](/clojure/clojure_sequences_rest.htm)返回除第一个元素之外的整个序列。 |
| 9 | [种类](/clojure/clojure_sequences_sort.htm)返回已排序的元素序列。 |
| 10 | [降低](/clojure/clojure_sequences_drop.htm)根据需要删除的元素数量从序列中删除元素。 |
| 11 | [后取](/clojure/clojure_sequences_takelast.htm)获取序列中的最后一个元素列表。 |
| 12 | [拿](/clojure/clojure_sequences_take.htm)从序列中获取第一个元素列表。 |
| 13 | [分裂于](/clojure/clojure_sequences_splitat.htm)将项目序列分为两部分。指定了应该发生分割的位置。 |*