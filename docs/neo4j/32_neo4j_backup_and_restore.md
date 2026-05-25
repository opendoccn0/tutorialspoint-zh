# Neo4j - 备份和恢复

* * *

在实时应用中，我们应该定期对应用数据库进行备份，以便在任何故障点都能恢复到某种工作状态。

此规则适用于 RDBMS 和 NoSQL 数据库。

在本节中，我们将讨论两项重要的 DBA 任务。

*   如何备份 Neo4j 数据库。
*   如何将 Neo4j 数据库恢复到特定备份。

**注意**- 这些步骤仅适用于 Windows 操作系统。我们应该使用类似的命令在其他操作系统中执行相同的步骤。

## Neo4j 数据库备份

**步骤 1** - 使用以下路径单击“Neo4j Community” -

Windows“开始”按钮→“所有程序”→“Neo4j 社区”→“Neo4j 社区”

默认情况下，它选择**c:\Users\[用户名]\Documents\Neo4j\default.graphdb。**但是，如果我们愿意，我们可以将路径更改为不同的目录。

**步骤 2** - 这里我们已更改为 Neo4j 数据库文件夹。

C:\Ne04j2.0db

![社区设置](img/350c100a33f000c1ea5b0d858bb91fb8.png)

**步骤 3** - 单击“开始”按钮。

![浏览站](img/aeffe22fbfcd3322c573c3f51143eff3.png)

服务器启动后，我们可以观察到 Neo4j 数据库文件在指定目录中生成。

![观察目录](img/1b3032cc57d1d6fae7003ef3c3aa574e.png)

在进行数据库备份之前，我们应该做的第一件事就是关闭 Neo4j 数据库服务器。

**步骤 4** - 单击“停止”按钮关闭服务器。

![社区设置](img/350c100a33f000c1ea5b0d858bb91fb8.png)

Neo4j 数据库文件位于 C:\Ne04j2.0db

![观察目录](img/1b3032cc57d1d6fae7003ef3c3aa574e.png)

**步骤 5** - 打开命令提示符。

![命令提示符](img/089f42350bd7689e00ccde8b3fc72cc2.png)

**步骤 6** - 在 C:\Neo4j 创建文件夹“Neo4jDbBackup-01”（这可能是文件系统中的任何位置）。

```
mkdir C:\Neo4j\Neo4jDbBackup-01 

```

![命令MKDIR](img/e6e75458bfe1d47ca5739e497225a7fa.png)

它在指定的文件系统位置“C:\Neo4j\”创建一个新文件夹“Neo4jDbBackup-01”

![新目录](img/1f0884cebe91d851c366a07323e05a65.png)

**步骤 7** - 键入以下命令并按 Enter 键。

```
copy C:\Ne04j2.0db C:\Neo4j\Neo4jDbBackup-01 

```

![备份命令](img/a93c7014b41f3869da54f4c246f0c92f.png)

![复制声明](img/cc34fd5aad34b8a41bd71b6964bcabe5.png)

这意味着我们的文件被复制到所需的目标文件夹。访问该文件夹并观察该文件夹包含我们的数据库文件。

![数据库文件](img/e438c5a4daf1b2050424716c82d06d47.png)

**步骤 8** - 使用任何 Windows 压缩/解压缩工具（如 WinZip、7 Zip 或 WinRAR）来压缩我们的数据库文件夹。

![ZIP文件夹](img/d32af0dd1edefc7492fb880d4b7dfd21.png)

**步骤 9** - 现在我们的 Neo4jDbBackup-01.zip 文件已创建。如果您的文件系统有任何内存限制，请删除“C:\Neo4j\”处的“Neo4jDbBackup-01”文件夹

![内存限制](img/309ff1d339656397073c70753fd8ac55.png)

## Neo4j 数据库恢复

**步骤 1** - 关闭数据库服务器。请参考前面的步骤关闭服务器。

![社区设置](img/350c100a33f000c1ea5b0d858bb91fb8.png)

**步骤 2** - 清空当前数据库文件夹。

![当前数据库](img/9a3c6b335a7279e3349df686654e661c.png)

**步骤 3** - 使用任何 Windows 压缩/解压缩工具（例如 WinZip、7 Zip 或 WinRar）来解压缩我们的备份文件夹。

![提取文件](img/95fcc0024c784da4a33c86186616ba52.png)

**步骤 4** - 打开命令提示符并执行以下命令。

```
Copy C:\Neo4j\Neo4jDbBackup-01 C:\Ne04j2.0db 

```

![执行](img/c271ba83abe54b17d3a37891bf76fc83.png)

现在我们可以观察到我们的数据库文件夹包含工作备份文件

**步骤 5** - 单击“启动”按钮启动服务器。

![社区设置](img/350c100a33f000c1ea5b0d858bb91fb8.png)

![浏览站](img/aeffe22fbfcd3322c573c3f51143eff3.png)

**步骤 6** - 执行一些 MATCH + RETURN 命令来验证我们是否已正确恢复数据库。