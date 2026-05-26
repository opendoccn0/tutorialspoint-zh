# SAS - 写入数据集

* * *

与读取数据集类似，SAS 可以以不同的格式写入数据集。它可以将 SAS 文件中的数据写入普通文本文件。这些文件可以被其他软件程序读取。SAS 使用 `PROC EXPORT` 写入数据集。

## 过程出口

它是一个 SAS 内置程序，用于导出 SAS 数据集，以便将数据写入不同格式的文件。

### 句法

在 SAS 中编写过程的基本语法是 -

```
PROC EXPORT 
DATA = libref.SAS data-set (SAS data-set-options)
OUTFILE = "filename" 
DBMS = identifier LABEL(REPLACE);
```

以下是所使用参数的描述 -

*   `SAS data-set` 是正在导出的数据集名称。SAS 可以通过创建可由不同操作系统读取的文件来与其他应用程序共享其环境中的数据集。它使用内置的 EXPORT 功能以各种格式输出数据集文件。在本章中，我们将看到使用 `proc export` 以及选项 `dlm` 和 `dbms` 写入 SAS 数据集。

*   `SAS data-set-options` 用于指定要导出的列的子集。

*   `filename` 是数据写入的文件的名称。

*   `identifier` 用于提及将写入文件的分隔符。

*   `LABEL` 选项用于提及写入文件的变量的名称。

### 例子

我们将使用 `SASHELP` 库中提供的名为 `cars` 的 SAS 数据集。我们将其导出为空格分隔的文本文件，其代码如以下程序所示。

```
proc export data = sashelp.cars
   outfile = '/folders/myfolders/sasuser.v94/TutorialsPoint/car_data.txt'
   dbms = dlm;
   delimiter = ' ';
   run;
```

执行上述代码时，我们可以看到输出为文本文件，右键单击它可以查看其内容，如下所示。

![写数据集结果](img/3426781cca42ee733d09a7b1753f71f7.png)

## 写入 CSV 文件

为了写入逗号分隔的文件，我们可以使用带有值“csv”的 `dlm` 选项。以下代码写入文件 `car_data.csv`。

```
proc export data = sashelp.cars
   outfile = '/folders/myfolders/sasuser.v94/TutorialsPoint/car_data.csv'
   dbms = csv;
   run;
```

执行上述代码后，我们得到以下输出。

![写入数据集_csv](img/d3b4383d7078824324f7b788b9264c88.png)

## 写入制表符分隔文件

为了编写制表符分隔的文件，我们可以使用带有值“tab”的 `dlm` 选项。以下代码写入文件 `car_tab.txt`。

```
proc export data = sashelp.cars
   outfile = '/folders/myfolders/sasuser.v94/TutorialsPoint/car_tab.txt'
   dbms = csv;
   run;
```

数据也可以写入 HTML 文件，我们将在输出传送系统章节中看到这一点。