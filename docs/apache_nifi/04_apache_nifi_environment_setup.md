# Apache NiFi - 环境设置

* * *

本章我们将学习Apache NiFi的环境搭建。Apache NiFi的安装步骤如下：

**步骤 1** - 在您的计算机中安装当前版本的 Java。请在您的机器中设置JAVA_HOME。您可以检查版本，如下图所示：

在 Windows 操作系统 (OS) 中（使用命令提示符） -

```
> java -version

```

在 UNIX 操作系统中（使用终端）：

```
$ echo $JAVA_HOME

```

**步骤 2** - 从[https://nifi.apache.org/download.html下载 Apache NiFi](https://nifi.apache.org/download.html)

*   对于 Windows 操作系统下载 ZIP 文件。

*   对于 UNIX 操作系统，下载 TAR 文件。

*   对于 docker 镜像，请访问以下链接[https://hub.docker.com/r/apache/nifi/。](https://hub.docker.com/r/apache/nifi/.)

**步骤 3** - Apache NiFi 的安装过程非常简单。该过程因操作系统而异 -

*   **Windows 操作系统**- 解压 zip 包并安装 Apache NiFi。

*   **UNIX 操作系统**- 在任何位置提取 tar 文件并安装 Logstash。

```
$tar -xvf nifi-1.6.0-bin.tar.gz

```

**步骤 4** - 打开命令提示符，进入 NiFi 的 bin 目录。例如C:\nifi-1.7.1\bin，执行run-nifi.bat文件。

```
C:\nifi-1.7.1\bin>run-nifi.bat

```

**步骤 5** - 启动 NiFi UI 需要几分钟时间。用户可以检查nifi-app.log，一旦NiFi UI启动，用户可以输入**http://localhost:8080/nifi/**来访问UI。