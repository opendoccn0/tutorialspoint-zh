# Metasploit - 基本命令

* * *

在本章中，我们将讨论 Metasploit 中经常使用的一些基本命令。

首先，在 Kali 中打开 Metasploit 控制台。您可以按照以下路径执行此操作：应用程序 → 漏洞利用工具 → Metasploit。

![Metasploit 控制台](img/537b96bfd91c3a304ad9d56bb9ccbcd1.png)

打开 Metasploit 控制台后，您将看到以下屏幕。红色下划线突出显示的是 Metasploit 的版本。

![Metasploit版本](img/69b7d769eded362e0cf7714c8bdcf9c4.png)

## 帮助命令

如果您在控制台上输入**帮助**命令，它将显示 Metasploit 中的核心命令列表及其描述。

![帮助命令](img/ccc3dcf2cdb161878bd2410f3b792f03.png)

## msfupdate 命令

**msfupdate**是一个重要的管理命令。它用于使用最新的漏洞利用来更新 Metasploit。运行此命令后，您将需要等待几分钟才能完成更新。

![msfupdate 命令](img/b9601cdebf4514491473cb984c64533f.png)

## 搜索命令

**搜索**是 Metasploit 中的一个强大命令，您可以使用它来查找您想要查找的内容。例如，如果您想查找与 Microsoft 相关的漏洞，那么命令将是 -

```
msf >search name:Microsoft type:exploit

```

这里，**search**是命令，**name**是您要查找的对象的名称，**type**是您要搜索的脚本类型。

![搜索命令](img/808c6cd5148d9782ed0e06d96ba7ce6d.png)

## 信息命令

**info**命令提供有关模块或平台的信息，例如使用位置、作者是谁、漏洞参考及其有效负载限制。

![信息命令](img/93a12bee1d68f68aa3e1305939443899.png)