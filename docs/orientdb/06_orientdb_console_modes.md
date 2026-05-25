# OrientDB - 控制台模式

* * *

OrientDB 控制台是一个 Java 应用程序，用于针对 OrientDB 数据库和服务器实例工作。OrientDB 支持多种控制台模式。

## 互动模式

这是默认模式。只需执行以下脚本**bin/console.sh**（或MS Windows 系统中的**bin/console.bat ）即可启动控制台。**确保有执行权限。

```
OrientDB console v.1.6.6 www.orientechnologies.com 
Type 'help' to display all the commands supported.

orientdb>

```

完成后，控制台就准备好接受命令。

## 批处理模式

要以批处理模式执行命令，请运行以下**bin/console.sh**（或MS Windows 系统中的**bin/console.bat**）脚本，传递所有用分号“;”分隔的命令。

```
orientdb> console.bat "connect remote:localhost/demo;select * from profile"

```

或者调用控制台脚本，以文本格式传递文件名，其中包含要执行的命令列表。命令必须用分号“;”分隔。

### 例子

Command.txt 包含要通过 OrientDB 控制台执行的命令列表。以下命令接受 command.txt 文件中的一批命令。

```
orientdb> console.bat commands.txt 

```

在批处理模式下，您可以通过将“ignoreErrors”变量设置为 true 来忽略错误，让脚本继续执行。

```
orientdb> set ignoreErrors true

```

## 启用回声

当您在管道中运行控制台命令时，您将需要显示它们。通过在开始时将其设置为属性来启用命令的“回显”。以下是在 OrientDB 控制台中启用 echo 属性的语法。

```
orientdb> set echo true

```