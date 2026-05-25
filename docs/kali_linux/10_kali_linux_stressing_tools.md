# Kali Linux - 压力工具

* * *

压力工具用于创建 DoS 攻击或为不同的应用程序创建压力测试，以便为未来采取适当的措施。

所有压力测试工具都可以在应用程序→02-漏洞分析→压力测试中找到。

![漏洞分析](img/8ffeace7d4572a7532160be06cf2584c.png)

所有压力测试将在 IP 为 192.168.1.102 的 metsploitable 机器上完成

![压力测试](img/99871e707a0881ee55c928da2c275c26.png)

## 慢速http测试

Slowhttptest是DoS攻击工具之一。它特别使用HTTP协议与服务器连接并保持CPU和RAM等资源的繁忙。让我们详细看看如何使用它并解释它的功能。

要打开slowhttptest，首先打开终端并输入**“slowhttptest –parameters”**。

您可以输入“slowhttptest –h”来查看您需要使用的所有参数。如果您收到输出“找不到命令”，您必须首先输入**“apt-get install Slowhttptest”**。

![显示 Http 测试](img/1268d5e9b305c9e8f570b58071494eb0.png)

![找不到命令](img/c9fccafd3924676f22a1f8b6a84e4bfe.png)

然后安装后，再次输入**slowhttptest –h**

![慢速头球](img/a66752cdbee6c727ca9a96e158d64fd7.png)

输入以下命令 -

```
slowhttptest -c 500 -H -g -o outputfile -i 10 -r 200 -t GET –u 
http://192.168.1.202/index.php -x 24 -p 2

```

在哪里，

*   **(-c 500) = 500 个**连接

*   **(-H)** = Slowloris 模式

*   **-g** = 生成统计数据

*   **-o 输出文件**=输出文件名

*   **-i 10** = 使用10秒等待数据

*   **-r 200** = 200 个连接 -t GET = GET 请求

*   **-u http://192.168.1.202/index.php** = 目标网址

*   **-x 24** = 最大长度 24 字节

*   **-p 2** = 2 秒超时

![时间 秒数](img/1ea6fe3ffddf932f57ee4c298c6520c8.png)

测试开始后，输出将如以下屏幕截图所示，您可以在其中注意到该服务可用。

![测试开始](img/123971c6a13ab10d6d87953d8b564823.png)

一段时间后，287 连接处的服务出现故障。这意味着服务器最多可以处理 287 个 HTTP 连接。

![联系](img/5950cd19f38895b6a85460b6d91fdfba.png)

## 邀请洪水

Inviteflood 是通过 UDP/IP 泛洪的 SIP/SDP INVITE 消息。它可以在各种 Linux 发行版上执行。它通过发送多个 INVITE 请求对 SIP 设备进行 DoS（拒绝服务）攻击。

要打开 Inviteflood，首先打开终端并输入**“inviteflood –parameters”**

如需帮助，您可以使用**“inviteflood –h”**

![邀请洪水](img/5307d7f54e29287e90d27f58a8018d08.png)

接下来，您可以使用以下命令 -

```
inviteflood eth0 target_extension  target_domain target_ip number_of_packets

```

在哪里，

*   **target_extension**是 2000

*   **目标域**是 192.168.xx

*   **target_ip**是 192.168.xx

*   **number_of_packets**为 1

*   **-a**是SIP帐户的别名

![目标执行](img/bfbed2f9186f11ca333bd6b0861b9ea8.png)

## 雅克斯洪水

Iaxflood 是一种 VoIP DoS 工具。要打开它，请在终端中输入**“iaxflood sourcename destinationname numpackets” 。**

要了解如何使用，请输入**“iaxflood –h”**

![雅克斯洪水](img/ea2a781707559b5e3ea59ca0fa15d73a.png)

## thc-ssl-dos

THC-SSL-DOS是一个验证SSL性能的工具。建立安全的 SSL 连接需要服务器上的处理能力比客户端多 15 倍。THCSSL-DOS 通过使服务器超载并将其从互联网上删除来利用这种不对称特性。

以下是命令 -

```
thc-ssl-dos victimIP httpsport –accept 

```

在这个例子中，它将是 -

```
thc-ssl-dos 192.168.1.1 443 –accept 

```

其输出如下 -

![SSL 性能](img/51ab4f7afa5ecfe8430bcf1fc33d8dc3.png)

![SSL 错误](img/220b7ee4eb8dbc49a5cdaf1ca77587bf.png)