# Clojure - 字符串

***

在 Clojure 中，字符串文字是通过将字符串文本括在引号中来构造的。Clojure 中的字符串需要使用双引号构建，例如“Hello World”。

## 例子

以下是 Clojure 中字符串的使用示例。

[现场演示](http://tpcg.io/tLSTLI)

```
(ns clojure.examples.hello
   (:gen-class))
(defn hello-world []
   (println "Hello World")
   (println "This is a demo application"))
(hello-world)
```

## 输出

上述程序产生以下输出。

```
Hello World
This is a demo application
```

## 基本字符串操作

Clojure 有许多可以对字符串执行的操作。以下是操作。

| 先生。 | 字符串操作及说明 |
| --- | --- |
| 1 | [`str`](/clojure/clojure_str.htm) 字符串的连接可以通过简单的 `str` 函数来完成。 |
| 2 | [`format`](/clojure/clojure_strings_format.htm) 字符串的格式化可以通过简单的 `format` 函数来完成。`format` 函数使用 `java.lang.String.format` 格式化字符串。 |
| 3 | [`count`](/clojure/clojure_strings_count.htm) 返回字符串中的字符数。 |
| 4 | [`subs`](/clojure/clojure_strings_subs.htm) 返回 's' 的子字符串，从 start 开始，到 end（默认为字符串长度）结束（不包括）。 |
| 5 | [`compare`](/clojure/clojure_strings_compare.htm) 当“x”在逻辑上“小于”、“等于”或“大于”、“y”时，返回负数、零或正数。 |
| 6 | [`lower-case`](/clojure/clojure_strings_lowercase.htm) 将字符串转换为全部小写。 |
| 7 | [`upper-case`](/clojure/clojure_strings_uppercase.htm) 将字符串转换为全部大写。 |
| 8 | [`join`](/clojure/clojure_strings_join.htm) 返回集合中所有元素的字符串，由 `(seq collection)` 返回，由可选分隔符分隔。 |
| 9 | [`split`](/clojure/clojure_strings_split.htm) 根据正则表达式分割字符串。 |
| 10 | [`split-lines`](/clojure/clojure_strings_splitlines.htm) 分割字符串基于转义字符 `\n` 或 `\r\n`。 |
| 11 | [`reverse`](/clojure/clojure_strings_reverse.htm) 反转字符串中的字符。 |
| 12 | [`replace`](/clojure/clojure_strings_replace.htm) 用替换字符串替换字符串中匹配的所有实例。 |
| 13 | [`trim`](/clojure/clojure_strings_trim.htm) 删除字符串两端的空格。 |
| 14 | [`triml`](/clojure/clojure_strings_triml.htm) 删除字符串左侧的空格。 |
| 15 | [`trimr`](/clojure/clojure_strings_trimr.htm) 删除字符串右侧的空格。 |