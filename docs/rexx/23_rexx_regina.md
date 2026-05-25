# 雷克斯 - 里贾纳

* * *

Regina 是另一个可用于编译和运行 Rexx 程序的 Rexx 解释器。Regina 的官方网站是 - [www.regina-rexx.sourceforge.net/](http://regina-rexx.sourceforge.net/)

![雷吉娜·雷克斯 翻译](img/a972fc4d138fce6131766cd17dc1151e.png)

使用 Regina 的一些优点如下 -

*   Regina 可以在任何平台上运行，无论是 Windows、Linux 还是 Mac OS。

*   里贾纳按照所有可用标准工作。

*   Regina 拥有大量的社区追随者，因此有很多论坛和学习材料可供 Regina 使用。

*   Regina 有很多可用于编写和测试 Rexx 程序的工具。

*   在 Regina 中，您可以运行默认 Rexx 解释器中无法运行的命令。例如，如果包含某些配置设置，则实际上可以运行基本的系统级命令，这在 Rexx 中是不可能的。

当您通过**第 2 章 – Rexx 环境**中记录的安装方式安装 Rexx 时，Regina 解释器会随之安装。

现在让我们看看使用 Regina 时可用的一些常用方法。这些功能是正常使用时无法使用的扩展功能。

要使用扩展功能，您需要包含以下代码行。这使得可以使用 Regina 扩展功能。

```
options arexx_bifs 

```

其次，在运行所有 Rexx 程序时，使用以下命令。

```
regina main.rexx 

```

**在哪里，**

*   **regina** - 这是用于 Rexx 程序的解释器。

*   **main.rexx** - 您的 Rexx 程序。

我们现在将详细讨论**Regina Rexx Interpreter 的各种功能**。

| 先生。 | Regina Rexx 解释器的功能 |
| 1 | [企业对消费者](/rexx/rexx_b2c.htm)该方法用于将二进制值转换为字符串值。 |
| 2 | [位计算](/rexx/rexx_bitcomp.htm)该方法用于逐位比较 2 个位串。 |
| 3 | [比特斯特](/rexx/rexx_bittst.htm)该方法用于指示位串中指定位的状态。 |
| 4 | [寻找](/rexx/rexx_find.htm)此方法用于搜索一个字符串在另一个字符串中第一次出现的位置。 |
| 5 | [获取环境](/rexx/rexx_getenv.htm)此方法返回系统上的环境变量的值。 |
| 6 | [获取pid](/rexx/rexx_getpid.htm)该方法用于获取当前正在运行的进程id的值。 |
| 7 | [散列](/rexx/rexx_hash.htm)此方法以十进制数形式返回字符串的哈希属性。它还更新字符串的内部哈希值。 |
| 8 | [证明合法](/rexx/rexx_justify.htm)该方法用于根据长度值添加对齐或修剪字符串的值。 |
| 9 | [普特恩夫](/rexx/rexx_putenv.htm)该方法用于设置环境变量的值。 |
| 10 | [目录](/rexx/rexx_directory.htm)此方法获取系统上当前目录的值。 |
| 11 | [目录](/rexx/rexx_chdir.htm)此方法更改系统上当前工作目录的值。 |
| 12 | [兰杜](/rexx/rexx_randu.htm)此方法返回 0 到 1 之间的伪随机数。 |