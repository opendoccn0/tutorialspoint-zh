# Clojure - 集

**Clojure 中的集合**是一组唯一值。集合是在 Clojure 中借助 `set` 命令创建的。

## 例子

以下是在 Clojure 中创建集合的示例。

[*现场演示*](http://tpcg.io/qFenpB)

```
(ns clojure.examples.example
   (:gen-class))
(defn example []
   (println (set '(1 1 2 2))))
(example)
```

## 输出

上面的代码产生以下输出。

```
#{1,2}
```

以下是 Clojure 中可用于集合的方法。

| 编号 | 方法及说明 |
| :--- | :--- |
| 1 | [`排序集`](/clojure/clojure_sortedset.htm) 返回一组已排序的元素。 |
| 2 | [`得到`](/clojure/clojure_get.htm) 返回索引位置处的元素。 |
| 3 | [`包含？`](/clojure/clojure_contains.htm) 找出集合是否包含某个元素。 |
| 4 | [`连杰`](/clojure/clojure_sets_conj.htm) 将一个元素追加到集合中并返回新的元素集。 |
| 5 | [`迪斯杰`](/clojure/clojure_disj.htm) 从集合中分离一个元素。 |
| 6 | [`联盟`](/clojure/clojure_union.htm) 返回一个集合，该集合是输入集合的并集。 |
| 7 | [`不同之处`](/clojure/clojure_difference.htm) 返回一个集合，该集合是第一个集合，不含其余集合的元素。 |
| 8 | [`路口`](/clojure/clojure_intersection.htm) 返回一个集合，该集合是输入集合的交集。 |
| 9 | [`子集？`](/clojure/clojure_subset.htm) `set1` 是 `set2` 的子集吗？ |
| 10 | [`超集？`](/clojure/clojure_superset.htm) `set1` 是 `set2` 的超集吗？ |