# Pentaho - 安装

现在让我们学习如何安装和配置 Pentaho Reporting Designer。

## 先决条件

Pentaho Reporting引擎需要Java环境。因此，在安装 Pentaho Reporting 之前，请确保您的系统上有 Java。根据您正在使用的平台，使用下表中的命令来验证您的 Java 安装。

| 操作系统 | 命令 | 输出 |
| --- | --- | --- |
| Windows | 打开命令提示符：`>java -version` | `java版本“1.7.0_60”Java(TM) SE 运行时环境（版本 1.7.0_60b19）Java HotSpot(TM) 64 位服务器 VM（内部版本 24.60-b09，混合模式）` |
| Linux | 打开终端：`$ java –version` | `java版本“1.7.0_60”OpenJDK 运行时环境 (rhel-2.3.10.4.el6_4x86_64) OpenJDK 64 位服务器 VM（内部版本 60.7-b01，混合模式）` |
| MacOS | 打开终端：`$ java –version` | `java版本“1.7.0_60”Java(TM) SE 运行时环境（版本 1.7.0_60b19）Java HotSpot(TM) 64 位服务器 VM（内部版本 24.60-b09，混合模式）` |

如果您的系统上尚未安装 Java，请使用以下链接下载并安装[Java](http://www.tutorialspoint.com/java/java_environment_setup.htm)。

## 下载 Pentaho 报告

使用以下链接下载最新版本的 Pentaho Reporting Designer。在本教程中，我们使用版本 3.7.0。

| 操作系统 | 下载 Pentaho 报表设计器的 URL 链接 |
| --- | --- |
| Windows | [适用于 Windows 的 Pentaho 报表设计器 3.7](http://sourceforge.net/projects/jfreereport/files/04.%20Report%20Designer/3.7.0-stable/prd-ce-3.7.0-stable.zip/download) |
| Linux | [适用于 Linux 的 Pentaho 报表设计器 3.7](http://sourceforge.net/projects/jfreereport/files/04.%20Report%20Designer/3.7.0-stable/prd-ce-3.7.0-stable.tar.gz/download) |
| MacOS | [适用于 Mac 操作系统的 Pentaho 报表设计器 3.7](http://sourceforge.net/projects/jfreereport/files/04.%20Report%20Designer/3.7.0-stable/prd-ce-mac-3.7.0-stable.tar.gz/download) |

## 安装 Pentaho 报告

下载文件后，您将找到一个名为`prd-ce-3.7.0-stable`的 Pentaho Reporting Designer 存档文件。应按照下表中的说明提取该存档。

| 操作系统 | 安装说明 |
| --- | --- |
| **Windows** | *   使用解压缩工具解压缩下载的文件`prd-ce-3.7.0-stable.zip`。
*   将解压的文件夹 (`prd-ce-3.7.0-stable`) 复制到`c:\`目录中。
*   打开`c:\prd-ce-3.7.0-stable\report-designer`目录。
*   双击`reportdesigner.bat`文件启动Pentaho Reporting Designer。 |
| **Linux** | *   使用以下命令提取下载的文件`prd-ce-3.7.0-stable.tar.gz`。
```bash
$ tar –zxvf prd-ce-3.7.0-stable.tar.gz
```
*   使用以下命令将提取的文件夹（`prd-ce-3.7.0-stable`）复制到`/usr/local/`目录中。
```bash
# mv prd-ce-3.7.0-stable /usr/local/
```
*   打开`/usr/local/prd-ce-3.7.0-stable/report-designer`目录并使用以下命令启动 Pentaho Reporting Designer。
```bash
$ cd /usr/local/prd-ce-3.7.0-stable/report-designer
$ report-designer.sh
``` |
| **苹果** | *   解压下载的文件`prd-ce-370-stable.tar.gz`。
*   您将在 Finder 中找到该文件夹。
*   将 Pentaho Report Designer 从 Finer 复制并粘贴到`/Application`文件夹中。
*   使用以下命令启动 Pentaho 报表设计器。
```bash
$ report-designer.sh
``` |

## 安装数据库驱动

Pentaho Reporting Designer 需要数据库连接来生成关系报告，因此您需要有一个 JDBC 驱动程序来与数据库通信。默认情况下，Pentaho提供了一些不同厂商的JDBC驱动程序来支持不同的数据库，例如MySQL、H2、HysonicSQL、Hive等。

所有默认的数据库驱动程序都可以在Pentaho Reporting Designer 的`/lib/`目录中找到。如果您想使用任何其他数据库，请下载相应的 JDBC 驱动程序并将其复制到 Pentaho Reporting Designer 的`/lib/`目录中。否则，您可以通过JDK附带的JDBC-ODBC桥驱动程序来使用ODBC驱动程序，该桥驱动程序（JDBC-ODBC）适用于所有数据库服务器。

在本教程中，我们使用 MySQL 数据库服务器，其各自的驱动程序已随 Pentaho lib（Pentaho 报告设计器的`/lib/`目录）文件下载。

## 安装附加字体

Pentaho Reporting 使用不同的字体来显示报告中的文本。生成 PDF 文件时，Pentaho 报告引擎需要访问物理字体文件。报告引擎搜索系统相关的字体路径以找到所有可用的字体。除了这些字体之外，您的 Java 运行时环境还可能提供其他字体，具体取决于您的 Java 和操作系统版本。

如果您计划创建带有嵌入字体的 PDF 文档，请确保仅使用报告引擎可以物理访问的字体。

无论您使用哪种操作系统，位于`JRE/lib/fonts/`中的所有字体文件始终可用于所有导出。