# Nagios - 命令

* * *

命令定义定义命令。命令包括服务检查、服务通知、服务事件处理程序、主机检查、主机通知和主机事件处理程序。Nagios 的命令定义在commands.cfg 文件中定义。

以下是定义命令的格式 -

```
define command {
   command_name command_name
   command_line command_line
}

```

**命令名称**- 该指令用于标识命令。联系人、主机和服务的定义通过命令名称引用。

**命令行**- 该指令用于定义当命令用于服务或主机检查、通知或事件处理程序时 Nagios 执行的内容。

## 例子

```
define command{
   command_name check_ssh
   command_line /usr/lib/nagios/plugins/check_ssh ‘$HOSTADDRESS$’
}

```

此命令将执行插件 - /usr/libl/nagios/plugins/check_ssh 并带有 1 个参数：'$HOSTADDRESS$'

使用此检查命令的非常短的主机定义可能与此处显示的类似 -

```
define host{
   host_name host_tutorial
   address 10.0.0.1
   check_command check_ssh
}

```

命令定义告诉如何执行主机/服务检查。它还定义了如何在发现任何问题时生成通知以及如何处理任何事件。有多个命令可以执行检查，例如检查 SSH 是否正常工作的命令、检查数据库是否启动并运行的命令、检查主机是否处于活动状态的命令等等。

有一些命令可以告诉用户基础设施中存在哪些问题。您可以在 Nagios 中创建自己的自定义命令或使用任何第三方命令，它们的处理方式类似于 Nagios 插件项目，它们之间没有区别。

您还可以在命令中传递参数，这为执行检查提供了更大的灵活性。这就是您需要定义带有参数的命令的方式 -

```
define command {
   command_name check-host-alive-limits
   command_line $USER5$/check_ping -H $HOSTADDRESS$ -w $ARG1$ -c $ARG2$ -p 5
}

```

上述命令的主机定义 -

```
define host {
   host_name system2
   address 10.0.15.1
   check_command check-host-alive-limits!1000.0,70%!5000.0,100%
}

```

您可以通过将外部命令添加到 Nagios 守护程序定期处理的命令文件中来在 Nagios 中运行外部命令。

使用外部命令，您可以在 Nagios 运行时完成许多检查。您可以暂时禁用一些检查，或强制某些检查立即运行，暂时禁用通知等。以下是 Nagios 中必须写入命令文件的外部命令的语法 -

```
[time] command_id;command_arguments

```

您还可以在此处查看可在 Nagios 中使用的所有外部命令的列表 - [https://assets.nagios.com/downloads/nagioscore/docs/externalcmds/](https://assets.nagios.com/downloads/nagioscore/docs/externalcmds/)