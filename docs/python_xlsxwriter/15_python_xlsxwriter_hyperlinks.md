# Python XlsxWriter - 超链接

* * *

超**链接**是一个字符串，单击该字符串会将用户带到某个其他位置，例如 URL、同一工作簿中的另一个工作表或计算机上的另一个工作簿。Worksheet 类为此提供了**write_url()方法。**还可以使用 url 属性将超链接放置在文本框中。

首先，让我们了解**write_url()**方法。除了 Cell 位置之外，它还需要定向到的 URL 字符串。

```
import xlsxwriter

workbook = xlsxwriter.Workbook('hello.xlsx')
worksheet = workbook.add_worksheet()
worksheet.write_url('A1', 'https://www.tutorialspoint.com/index.htm')

workbook.close()

```

该方法有一些可选参数。一种是Format对象，用于配置要显示的URL的字体、颜色属性。我们还可以为 URL 指定工具提示字符串和显示文本。如果未给出文本，则 URL 本身会出现在单元格中。

## 例子

支持的不同类型的 URL 包括**http://**、**https://**、**ftp://**和**mailto:**。在下面的示例中，我们使用这些 URL。

```
import xlsxwriter

workbook = xlsxwriter.Workbook('hello.xlsx')
worksheet = workbook.add_worksheet()

worksheet.write_url('A1', 'https://www.tutorialspoint.com/index.htm')
worksheet.write_url('A3', 'http://localhost:8080')
worksheet.write_url('A5', 'ftp://www.python.org')
worksheet.write_url('A7', 'mailto:dummy@abc.com')

workbook.close()

```

## 输出

运行上述代码并使用 Excel打开**hello.xlsx文件。**

![超链接1](img/d436f621ea0e2753088bc1d94aded7b0.png)

## 例子

我们还可以插入到同一工作簿中另一个工作簿或另一个工作簿的超链接。这是通过在本地 URI上添加**internal:**或**external:前缀来完成的。**

```
import xlsxwriter

workbook = xlsxwriter.Workbook('hello.xlsx')
worksheet = workbook.add_worksheet()

worksheet.write_url('A1', 'internal:Sheet2!A1', string="Link to sheet2", tip="Click here")
worksheet.write_url('A4', "external:c:/test/testlink.xlsx", string="Link to other workbook")

workbook.close()

```

## 输出

请注意，**字符串**和**提示参数作为****链接**和**工具提示**的替代文本给出。上述程序的输出如下 -

![超链接2](img/bfd4af1dc2bfe8f02922170b797ab941.png)