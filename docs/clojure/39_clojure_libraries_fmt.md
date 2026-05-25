# Clojure - 库

Clojure 库如此强大的原因之一是可用于 Clojure 框架的库的数量。我们已经在前面的示例中看到了许多用于 Web 测试、Web 开发、开发基于 swing 的应用程序的库，以及用于连接 MySQL 数据库的 `jdbc` 库。以下只是更多库的几个示例。

## 数据.xml

该库允许 Clojure 处理 XML 数据。要使用的库版本是 `org.clojure/data.xml "0.0.8"`。`data.xml` 支持解析和发出 XML。`parse` 函数将从 `Reader` 或 `InputStream` 读取 XML。

### 例子

以下是从字符串到 XML 的数据处理示例。

```clojure
(ns clojure.examples.example
   (use 'clojure.data.xml)
   (:gen-class))
(defn Example []
   (let [input-xml (java.io.StringReader. "<?xml version = \"1.0\"
      encoding = \"UTF-8\"?><example><clo><Tutorial>The Tutorial
      value</Tutorial></clo></example>")]
      (parse input-xml)))

#clojure.data.xml.Element{
   :tag :example, :attrs {}, :content (#clojure.data.xml.Element {
      :tag :clo, :attrs {}, :content (#clojure.data.xml.Element {
         :tag :Tutorial, :attrs {},:content ("The Tutorial value")})})}
(Example)
```

## 数据.json

该库允许 Clojure 处理 JSON 数据。要使用的库版本是 `org.clojure/data.json "0.2.6"`。

### 例子

以下是使用该库的示例。

[现场演示](http://tpcg.io/FcAxfJ)

```clojure
(ns clojure.examples.example
   (:require [clojure.data.json :as json])
   (:gen-class))
(defn Example []
   (println (json/write-str {:a 1 :b 2})))
(Example)
```

### 输出

上述程序产生以下输出。

```json
{\"a\":1,\"b\":2}
```

## 数据.csv

该库允许 Clojure 处理 CSV 数据。要使用的库版本是 `org.clojure/data.csv "0.1.3"`。

### 例子

以下是使用该库的示例。

```clojure
(ns clojure.examples.example
   (require '[clojure.data.csv :as csv]
      '[clojure.java.io :as io])
   (:gen-class))
(defn Example []
   (with-open [in-file (io/reader "in-file.csv")]
      (doall
      (csv/read-csv in-file)))
   (with-open [out-file (io/writer "out-file.csv")]
   (csv/write-csv out-file
      [[":A" "a"]
      [":B" "b"]])))
(Example)
```

在上面的代码中，`csv/read-csv` 函数将首先读取一个名为 `in-file.csv` 的文件，并将所有数据放入变量 `in-file` 中。接下来，我们使用 `csv/write-csv` 函数将所有数据写入名为 `out-file.csv` 的文件。