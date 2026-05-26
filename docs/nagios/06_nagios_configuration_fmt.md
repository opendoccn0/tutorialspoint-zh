# Nagios - 配置

在上一章中，我们已经看到了Nagios的安装。在本章中，让我们详细了解其配置。

Nagios的配置文件位于`/usr/local/nagios/etc`。这些文件显示在下面的屏幕截图中 -

![Nagios配置](img/d31f079b4824f516f408f82830ae11ab.png)

现在让我们了解每个文件的重要性 -

## nagios.cfg

这是Nagios核心的主要配置文件。该文件包含 Nagios 日志文件的位置、主机和服务状态更新间隔、锁定文件和 `status.dat` 文件。运行实例的 Nagios 用户和组在此文件中定义。它具有所有单独对象配置文件（如命令、联系人、模板等）的路径。

## cgi配置文件

默认情况下，Nagios的CGI配置文件名为`cgi.cfg`。它告诉 CGI 在哪里可以找到主配置文件。CGI 将读取主配置文件和主机配置文件以获取它们可能需要的任何其他数据。它包含所有用户和组信息及其权利和权限。它还具有 Nagios 所有前端文件的路径。

## 资源配置文件

您可以在此文件中定义 `$USERx$` 宏，这些宏又可以在主机配置文件的命令定义中使用。`$USERx$` 宏对于存储敏感信息（例如用户名、密码等）很有用。

它们还可以方便地指定插件和事件处理程序的路径 - 如果您决定将来将插件或事件处理程序移动到不同的目录，您只需更新一两个 `$USERx$` 宏，而不是修改大量命令定义。资源文件还可用于存储外部数据源（如 MySQL）的配置指令。

![资源](img/81ce6a631e87fa3fc40b6c55bc1bbf12.png)

![外部数据源](img/4531f5efbf815f99ee601498bdac4948.png)

对象目录内的配置文件用于定义命令、联系人、主机、服务等。

## 命令.cfg

此配置文件为您提供了一些示例命令定义，您可以在主机、服务和联系人定义中引用这些定义。这些命令用于检查和监控主机和服务。您可以在 Linux 控制台上本地运行这些命令，您还将获得所运行命令的输出。

### 例子

```
define command {
   command_name check_local_disk
   command_line $USER1$/check_disk -w $ARG1$ -c $ARG2$ -p $ARG3$
}

define command {
   command_name check_local_load
   command_line $USER1$/check_load -w $ARG1$ -c $ARG2$
}

define command {
   command_name check_local_procs
   command_line $USER1$/check_procs -w $ARG1$ -c $ARG2$ -s $ARG3$
}
```

## 联系人.cfg

该文件包含 Nagios 的联系人和组信息。默认情况下，Nagios 管理员已存在一名联系人。

### 例子

```
define contact {
   contact_name nagiosadmin
   use generic-contact
   alias Nagios Admin
   email avi.dunken1991@gmail.com
}

define contactgroup {
   contactgroup_name admins
   alias Nagios Administrators
   members nagiosadmin
}
```

## 模板.cfg

此配置文件为您提供了一些示例对象定义模板，这些模板由其他配置文件中的其他主机、服务、联系人等定义引用。

## 时间段.cfg

此配置文件为您提供了一些示例时间段定义，您可以在主机、服务、联系人和依赖项定义中引用这些定义。