# Beautiful Soup - 编码

---

所有 HTML 或 XML 文档均以某种特定编码（如 ASCII 或 UTF-8）编写。然而，当您将该 HTML/XML 文档加载到 `BeautifulSoup` 时，它已被转换为 Unicode。

```
>>> markup = "<p>I will display £</p>"
>>> Bsoup = BeautifulSoup(markup)
>>> Bsoup.p
<p>I will display £</p>
>>> Bsoup.p.string
'I will display £'
```

上面的行为是因为 `BeautifulSoup` 内部使用了名为 `UnicodeDammit` 的子库来检测文档的编码，然后将其转换为 Unicode。

然而，`UnicodeDammit` 并非总是正确，该死的猜对了。由于逐字节搜索文档来猜测编码，因此需要花费大量时间。如果您已经知道编码并将其作为 `from_encoding` 传递给 `BeautifulSoup` 构造函数，则可以节省一些时间并避免错误。

下面是 `BeautifulSoup` 将 ISO-8859-8 文档错误识别为 ISO-8859-7 的示例：

```
>>> markup = b"<h1>\xed\xe5\xec\xf9</h1>"
>>> soup = BeautifulSoup(markup)
>>> soup.h1
<h1>νεμω</h1>
>>> soup.original_encoding
'ISO-8859-7'
```

要解决上述问题，请使用 `from_encoding` 将其传递给 `BeautifulSoup`：

```
>>> soup = BeautifulSoup(markup, from_encoding="iso-8859-8")
>>> soup.h1
<h1>ולש </h1>
>>> soup.original_encoding
'iso-8859-8'
```

`BeautifulSoup` 4.4.0 添加的另一个新功能是 `exclude_encoding`。当您不知道正确的编码但确定 `UnicodeDammit` 会猜错时，可以使用它。

```
>>> soup = BeautifulSoup(markup, exclude_encodings=["ISO-8859-7"])
```

## 输出编码

`BeautifulSoup` 的输出是 UTF-8 文档，与 `BeautifulSoup` 输入的文档无关。在文档下方，波兰语字符采用 ISO-8859-2 格式。

```
html_markup = """
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<HTML>
<HEAD>
<META HTTP-EQUIV="content-type" CONTENT="text/html; charset=iso-8859-2">
</HEAD>
<BODY>
ą ć ę ł ń ó ś ź ż Ą Ć Ę Ł Ń Ó Ś Ź Ż
</BODY>
</HTML>
"""

>>> soup = BeautifulSoup(html_markup)
>>> print(soup.prettify())
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
   <head>
      <meta content="text/html; charset=utf-8" http-equiv="content-type"/>
   </head>
   <body>
      ą ć ę ł ń ó ś ź ż Ą Ć Ę Ł Ń Ó Ś Ź Ż
   </body>
</html>
```

在上面的示例中，如果您注意到，`<meta>` 标记已被重写，以反映从 `BeautifulSoup` 生成的文档现在为 UTF-8 格式。

如果您不希望生成的输出为 UTF-8，您可以在 `prettify()` 中指定所需的编码。

```
>>> print(soup.prettify("latin-1"))
b'<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">\n<html>\n <head>\n <meta content="text/html; charset=latin-1" http-equiv="content-type"/>\n </head>\n <body>\n ą ć ę ł ń \xf3 ś ź ż Ą Ć Ę Ł Ń \xd3 Ś Ź Ż\n </body>\n</html>\n'
```

在上面的示例中，我们对完整的文档进行了编码，但是您可以对 `soup` 中的任何特定元素进行编码，就像它们是 Python 字符串一样：

```
>>> soup.p.encode("latin-1")
b'<p>0My first paragraph.</p>'
>>> soup.h1.encode("latin-1")
b'<h1>My First Heading</h1>'
```

任何无法用您选择的编码表示的字符都将转换为数字 XML 实体引用。下面是一个这样的例子：

```
>>> markup = u"<b>\N{SNOWMAN}</b>"
>>> snowman_soup = BeautifulSoup(markup)
>>> tag = snowman_soup.b
>>> print(tag.encode("utf-8"))
b'<b>\xe2\x98\x83</b>'
```

如果您尝试将上述内容编码为 `latin-1` 或 `ascii`，它将生成 `☃`，表明没有相应的表示。

```
>>> print (tag.encode("latin-1"))
b'<b>☃</b>'
>>> print (tag.encode("ascii"))
b'<b>☃</b>'
```

## UnicodeDammit

`UnicodeDammit` 主要用于当传入文档的格式未知（主要是外语）并且我们想要以某种已知格式（Unicode）进行编码，并且我们不需要 `BeautifulSoup` 来完成所有这些操作时。