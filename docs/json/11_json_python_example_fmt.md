# JSON 与 Python

本章介绍如何使用 Python 编程语言对 JSON 对象进行编码和解码。让我们从准备环境开始使用 Python 进行 JSON 编程。

## 环境

在开始使用 Python 编码和解码 JSON 之前，您需要安装任何可用的 JSON 模块。在本教程中，我们下载并安装了 [Demjson](http://deron.meranda.us/python/demjson/)，如下所示：

```bash
$tar xvfz demjson-1.6.tar.gz
$cd demjson-1.6
$python setup.py install
```

## JSON 函数

| 功能 | 图书馆 |
| --- | --- |
| 编码 | 将 Python 对象编码为 JSON 字符串表示形式。 |
| 解码 | 将 JSON 编码的字符串解码为 Python 对象。 |

## 在 Python 中编码 JSON（编码）

Python `encode()` 函数将 Python 对象编码为 JSON 字符串表示形式。

### 句法

```python
demjson.encode(self, obj, nest_level=0)
```

### 例子

以下示例显示了使用 Python 处理 JSON 下的数组。

```python
#!/usr/bin/python
import demjson

data = [ { 'a' : 1, 'b' : 2, 'c' : 3, 'd' : 4, 'e' : 5 } ]

json = demjson.encode(data)
print json
```

执行时，这将产生以下结果：

```text
[{"a":1,"b":2,"c":3,"d":4,"e":5}]
```

## 在Python中解码JSON（解码）

Python 可以使用 `demjson.decode()` 函数来解码 JSON。此函数返回从 json 解码为适当的 Python 类型的值。

### 句法

```python
demjson.decode(self, txt)
```

### 例子

以下示例展示了如何使用 Python 来解码 JSON 对象。

```python
#!/usr/bin/python
import demjson

json = '{"a":1,"b":2,"c":3,"d":4,"e":5}';

text = demjson.decode(json)
print  text
```

执行时，它将产生以下结果：

```text
{u'a': 1, u'c': 3, u'b': 2, u'e': 5, u'd': 4}
```