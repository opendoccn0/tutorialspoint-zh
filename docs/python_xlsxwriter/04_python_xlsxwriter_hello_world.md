# Python XlsxWriter - 你好世界

* * *

## 入门

测试模块/库是否正常工作的第一个程序通常是编写 Hello world 消息。以下程序创建一个扩展名为 .XLSX 的文件。xlsxwriter模块中Workbook类的一个对象对应当前工作目录下的电子表格文件。

```
wb = xlsxwriter.Workbook('hello.xlsx')

```

接下来，调用Workbook 对象的**add_worksheet()**方法在其中插入新工作表。

```
ws = wb.add_worksheet()

```

现在，我们可以通过调用工作表对象的**write()**方法在 A1 单元格中添加 Hello World 字符串。它需要两个参数：单元格地址和字符串。

```
ws.write('A1', 'Hello world')

```

## 例子

**hello.py**的完整代码如下：

```
import xlsxwriter
wb = xlsxwriter.Workbook('hello.xlsx')
ws = wb.add_worksheet()
ws.write('A1', 'Hello world')
wb.close()

```

## 输出

执行上述代码后，会在当前工作目录下创建**hello.xlsx文件。**您现在可以使用 Excel 软件打开它。

![你好世界](img/b86b9bf2eb8e4d32cda9cb2acc7766ba.png)