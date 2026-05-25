# Q语言-维护函数

* * *

## .Q.en

**.Q.en**是一个二元函数，它有助于通过枚举符号列来展开表格。当我们处理历史数据库（展开、分区表等）时，它特别有用。-

```
.Q.en[`:directory;table]

```

其中**directory为****sym文件**所在历史数据库的主目录， **table**为要枚举的表。

不需要手动枚举表来将它们保存为展开表，因为这将通过以下方式完成：

```
.Q.en[`:directory_where_symbol_file_stored]table_name

```

## .Q.dpft

**.Q.dpft**函数有助于创建分区表和分段表。**它是.Q.en**的高级形式，因为它不仅可以展开表，还可以创建分区表。

**.Q.dpft**中使用了四个参数-

*   我们要在其中创建分区的数据库的符号文件句柄，

*   **q**我们将用来对表进行分区的数据值，

*   将应用parted (`p#) 属性的字段的名称（通常是`sym），以及

*   表名。

让我们举个例子看看它是如何工作的 -

```
q)tab:([]sym:5?`msft`hsbc`samsung`ibm;time:5?(09:30:30);price:5?30.25)

q).Q.dpft[`:c:/q/;2014.08.24;`sym;`tab]
`tab

q)delete tab from `
'type

q)delete tab from `/
'type

q)delete tab from .
'type

q)delete tab from `.
`.

q)tab
'tab

```

我们已经从内存中删除了表格**选项卡。**现在让我们从数据库加载它

```
q)\l c:/q/2014.08.24/

q)\a
,`tab

q)tab

   sym      time      price
-------------------------------
  hsbc    07:38:13   15.64201
  hsbc    07:21:05   5.387037
  msft    06:16:58   11.88076
  msft    08:09:26   12.30159
 samsung  04:57:56   15.60838

```

## .Q.chk

.Q.chk 是一个单子函数，其单个参数是根目录的符号文件句柄。它会在必要时通过检查根目录中的每个分区子目录来在分区中创建空表。

```
.Q.chk `:directory

```

其中**directory**是历史数据库的主目录。