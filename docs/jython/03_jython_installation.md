# Jython - 安装

* * *

在安装 Jython 2.7 之前，请确保系统已安装**JDK 7**或更高版本。Jython 以可执行 jar 文件的形式提供。[从 - http://www.jython.org/downloads.html](http://www.jython.org/downloads.html)下载它，然后双击其图标或运行以下命令 -

```
java -jar jython_installer-2.7.0.jar

```

安装向导将启动，其中必须提供安装选项。以下是系统安装过程。

向导的第一步要求您选择语言。

![向导](img/a08739121406dbc4ac91618134d652ed.png)

第二步提示您接受许可协议。

![许可协议](img/b381687eee7e603b2f8eeb6ddb0bddd0.png)

在下一步中，选择安装类型。建议选择标准安装。

![安装类型](img/b7f2c9e1d691b2ac8c0140fbb4d61523.png)

下一个屏幕会要求您确认您的选项，然后继续完成安装。

![概述](img/3c5a504d72eb9f70790c9b09ca6060da.png)

安装过程可能需要一些时间才能完成。

![安装正在进行中](img/718f8264d9342b8e2c6c469b6deecebe.png)

安装完成后，从目标目录内的 bin 目录中调用**jython.exe 。**假设 Jython 安装在**C:\jython27**中，从命令行执行以下命令。

```
C:\jython27\bin\jython

```

将出现Python提示符（>>>），在其前面可以执行任何Python语句或Python脚本。

![Python提示符](img/5e89cd9a31fc10574789eb817be27985.png)