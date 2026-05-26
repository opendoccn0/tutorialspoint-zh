# Kali Linux - 嗅探和欺骗

嗅探工具的基本概念就像窃听一样简单，Kali Linux 有一些用于此目的的流行工具。在本章中，我们将了解 Kali 中可用的嗅探和欺骗工具。

## 打嗝套件

`Burpsuite` 可以用作浏览器和网络服务器之间的嗅探工具，以查找网络应用程序使用的参数。

要打开 `Burpsuite`，请转到应用程序 → Web 应用程序分析 → `burpsuite`。

![网络分析](img/fca2d73c01180af8f120399e001d5849.png)

为了设置嗅探，我们将 `burpsuite` 配置为代理。为此，请转到`选项`，如以下屏幕截图所示。选中如图所示的框。

在这种情况下，代理 IP 将为 `127.0.0.1`，端口为 `8080`。

![代理服务器的IP](img/c71c464f5ef8108ce5c7f9e007ef33c3.png)

然后配置浏览器代理，即`burpsuite`机器的IP和端口。

![配置浏览器](img/b20dc59004b0075487fb6321f7e77227.png)

要开始拦截，请转到`代理`→`拦截`→单击“拦截已打开”。

继续在您想要查找用于测试漏洞的参数的网页上导航。

![截距](img/5dfeb6012c59f5d112ce7a3fcd509957.png)

在本例中，它是 IP `192.168.1.102` 的 `Metasploitable` 机器

![机器IP](img/d29e44507207bbb6a2c05a2bd7d75ae3.png)

转到“HTTP 历史记录”。在下面的屏幕截图中，红色箭头标记的线显示了最后一个请求。在 `Raw` 中，隐藏参数（例如会话 ID）和其他参数（例如用户名和密码）已用红色下划线表示。

![请求参数](img/1d739149f969bb3d66786f744b1d34bc.png)

## 米特普罗西

`mitmproxy` 是一个支持 SSL 的中间人 HTTP 代理。它提供了一个控制台界面，允许动态检查和编辑流量。

要打开它，请转到终端并输入 `mitmproxy -parameter`，要获取命令帮助，请输入 `mitmproxy –h`。

![米特代理](img/974c2091a85de89bf90e5d75fe9ca337.png)

要启动 `mitmproxy`，请输入 `mitmproxy –p portnumber`。在本例中，它是 `mitmproxy –p 80`。

![端口号](img/410be09c9350c5fb03cceed477792090.png)

## Wireshark

`Wireshark` 是最好的数据包分析器之一。它对帧级别的数据包进行深入分析。您可以从其官方网页获取有关 `Wireshark` 的更多信息：[https://www.wireshark.org/](https://www.wireshark.org/)。在 Kali 中，可以使用以下路径找到它 - 应用程序→嗅探和欺骗→`wireshark`。

![Wireshark](img/fab70e8495c53040cbcca119a4bccb32.png)

单击`wireshark`后，将打开以下GUI。

![Wireshark图形用户界面](img/950219dcfa2bb6c37d97723c2618e2ab.png)

单击“开始”，将开始抓包，如下图所示。

![抓包](img/e7510059d62f9f6d8cad0ccc098818ee.png)

## 安全带

`sslstrip` 是一种 MITM 攻击，它强制受害者的浏览器通过 HTTP 以纯文本方式进行通信，并且代理会修改来自 HTTPS 服务器的内容。为此，`sslstrip` 会“剥离”`https://` URL 并将其转换为 `http://` URL。

要打开它，请转至应用程序 → 09-嗅探和欺骗 → 欺骗和 MITM → `sslstrip`。

![欺骗](img/501d1cc5dcb67c9695268619f67a71c8.png) ![应用中间人](img/e8e111b6c7bf397c521694bb46d146a4.png)

要进行设置，请写入将所有 `80` 端口通信转发到 `8080`。

```
将所有 80 端口通信转发到 8080
```

![港口通讯](img/32215f39bb782045f490fcc069647325.png)

然后，启动所需端口的 `sslstrip` 命令。

![SSLtrip 命令](img/87ef9af0c2b0512b01b3d3839786e082.png)