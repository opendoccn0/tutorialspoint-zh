# SAS - 用户界面

SAS 程序是使用称为 SAS Studio 的用户界面创建的。

下面是各种窗口及其用法的描述。

## SAS 主窗口

这是您进入 SAS 环境时看到的窗口。左侧是导航窗格，用于导航各种编程功能。右侧是工作区，用于编写代码并执行代码。

![ui_main_screen1.JPG](img/56d97116b7fa641097506313e14d0f8a.png)

## 代码自动完成

这是一个非常强大的功能，有助于获取 SAS 关键字的正确语法，并提供该关键字的文档链接。

![ui_program_code2.JPG](img/5e270f8251ce6125778d441dc19fa402.png)

## 程序执行

代码的执行是通过按运行图标（左侧第一个图标）或 F3 按钮来完成的。

![ui_program_run_4.JPG](img/2f10d421179123a658fae4828ee5226c.png)

## 程序日志

已执行代码的日志可在“日志”选项卡下找到。它描述了有关程序执行的错误、警告或注释。您可以在该窗口中获取对代码进行故障排除的所有线索。

![ui_program_log_5.JPG](img/08d6efd8fabe281b6a5a6e4a26030866.png)

## 计划结果

代码执行的结果可以在“结果”选项卡中看到。默认情况下，它们的格式为 html 表格。

![ui_program_result_6.JPG](img/26842d760de978916380765da2078f82.png)

## 程序选项卡

导航区域包含创建和管理程序的功能。它还提供了与您的程序一起使用的预构建功能。

### 服务器文件和文件夹

在此选项卡下，我们可以创建其他程序、导入要分析的数据以及查询现有数据。它还可用于创建文件夹快捷方式。

![ui_program_multiple_7.JPG](img/241caa25573ae1e6a29ebf3e66c31541.png)

### 任务

“任务”选项卡提供了通过仅提供输入变量来使用内置 SAS 程序的功能。例如，在统计文件夹下，您可以找到一个 SAS 程序，只需提供 SAS 数据集名称和变量名称即可进行线性回归。

![ui_program_tasks_8.JPG](img/3986c10cd5dd3747c1f2835fb9f641ab.png)

### 片段

片段选项卡提供了编写 SAS 宏并从现有数据集生成文件的功能。

![ui_program_snippets_9.JPG](img/2bd086f34841a11c6aef46f420990e2a.png)

### 程序库

SAS 将数据集存储在 SAS 库中。临时库仅可用于单个会话，其名称为 WORK。但永久图书馆始终可用。

![ui_program_libraries_10.JPG](img/131ef6b3cfaddbb5829c800dfe8f88f7.png)

### 文件快捷方式

此选项卡用于访问存储在 SAS 环境外部的文件。此类文件的快捷方式存储在此选项卡下。

![ui_program_file_shortcuts_11.JPG](img/49106da6866ae78eb479d9e50bc217fd.png)