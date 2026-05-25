# 雷克斯 - Brexx

* * *

BRexx 是 Rexx 的轻量级实现。作为 Rexx 实现的一部分，它仍然提供许多功能。

## 设置 BRexx

BRexx 的第一步是在本地计算机上进行设置。为此，需要执行以下步骤 -

**步骤 1** - 前往 BRexx 下载网站 - [https://ftp.gwdg.de/pub/languages/rexx/brexx/html/rx.html](https://ftp.gwdg.de/pub/languages/rexx/brexx/html/rx.html)

![布雷克斯](img/b7010e7610488168cacf57d12785c781.png)

转到下载部分并下载产品。

**步骤 2** - 解压缩 Brexx 压缩文件的内容。

**步骤 3** - 将 BRexx\bin 路径添加到系统上的路径变量中。

**步骤 4** - 创建一个名为 RXLIB 的新变量并将其指向 Brexx 文件夹中的 lib 文件夹。

### 运行第一个 BRexx 程序

创建一个名为**main.rexx**的文件并将以下代码放入该文件中。

```
/* Main program */ 
say ‘hello’ 

```

要运行该程序，请运行以下命令。

```
rexx32 main.rexx 

```

当您运行上述命令时，您将得到以下输出。

```
hello

```

现在让我们讨论 BRexx 库中一些最常用的函数。

| 先生。 | BRexx 库中可用的函数 |
| 1 | [acos命令](/rexx/rexx_acos_command.htm)该命令用于获取数字的反余弦转换。 |
| 2 | [cos 命令](/rexx/rexx_cos_command.htm)该命令用于获取数字的余弦转换。 |
| 3 | [罪恶命令](/rexx/rexx_sin_command.htm)该命令用于获取数字的正弦转换。 |
| 4 | [asin 命令](/rexx/rexx_asin_command.htm)该命令用于获取数字的反正弦转换。 |
| 5 | [tan 命令](/rexx/rexx_tan_command.htm)该命令用于获取数字的正切转换。 |
| 6 | [阿坦命令](/rexx/rexx_atan_command.htm)该命令用于获取数字的反正切转换。 |
| 7 | [mkdir 命令](/rexx/rexx_mkdir_command.htm)该命令用于在当前工作目录中创建一个目录。 |
| 8 | [rmdir 命令](/rexx/rexx_rmdir_command.htm)该命令用于删除当前工作目录中的一个目录。 |
| 9 | [目录命令](/rexx/rexx_dir_command.htm)该命令用于返回整个目录列表。 |