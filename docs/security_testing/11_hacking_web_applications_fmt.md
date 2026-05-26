# 安全测试 - 黑客 Web 应用程序

我们可以使用多种方法作为执行攻击的参考。

## Web 应用程序 - 渗透测试方法

在开发攻击模型时可以考虑以下标准。

以下列表中，OWASP 最为活跃，贡献者也不少。我们将重点关注每个开发团队在设计 Web 应用程序之前都会考虑的 OWASP 技术。

*   [PTES - 渗透测试执行标准](http://www.pentest-standard.org/index.php/Main_Page)
*   [OSSTMM - 开源安全测试方法手册](http://www.isecom.org/research/)
*   [OWASP 测试技术 - 开放 Web 应用程序安全协议](https://www.owasp.org/index.php/Main_Page)

## OWASP 前 10 名

开放Web应用安全协议团队发布了近年来Web中较为普遍的十大漏洞。以下是基于 Web 的应用程序中更常见的安全缺陷列表。

![OWASP 前 10 名](img/c3cb953b5d3e8717ffaa754181cedf82.png)

## 应用 - 实践

为了理解每一项技术，让我们使用一个示例应用程序。我们将对“WebGoat”进行攻击，该 J2EE 应用程序是出于学习目的而明确开发的，存在安全缺陷。

有关 `WebGoat` 项目的完整详细信息可以位于 [https://www.owasp.org/index.php/Category:OWASP_WebGoat_Project](https://www.owasp.org/index.php/Category:OWASP_WebGoat_Project)。要下载 `WebGoat` 应用程序，请导航至 [https://github.com/WebGoat/WebGoat/wiki/Installation-(WebGoat-6.0)](https://github.com/WebGoat/WebGoat/wiki/Installation-(WebGoat-6.0)) 并转到下载部分。

要安装下载的应用程序，首先确保端口 `8080` 上没有运行任何应用程序。只需使用一个命令 `java -jar WebGoat-6.0.1-war-exec.jar` 即可安装它。更多详情请访问 [WebGoat安装](https://www.owasp.org/index.php/WebGoat_Installation)

安装后，我们应该能够通过导航到 `http://localhost:8080/WebGoat/attack` 来访问该应用程序，页面将显示如下。

![OWASP 前 10 名](img/b5e983553f39584698c46acfba2d853d.png)

我们可以使用登录页面中显示的访客或管理员的凭据。

## 网络代理

为了拦截客户端（浏览器）和服务器（在我们的案例中托管 `WebGoat` 应用程序的系统）之间的流量，我们需要使用 Web 代理。我们将使用 `Burp Proxy`，可以从 [https://portswigger.net/burp/download.html](https://portswigger.net/burp/download.html) 下载。

如果您下载 `burp suite` 的免费版本就足够了，如下所示。

![BURP 套件下载。](img/9a4bcb8da702de681e466ca417d547e8.png)

## 配置 Burp Suite

`Burp Suite` 是一个 Web 代理，可以拦截浏览器和 Web 服务器发送和接收的每个信息包。这有助于我们在客户端将信息发送到 Web 服务器之前修改内容。

![BURP 套件下载。](img/14f03759e1b55a7ca5cfc77641bae07e.png)

**步骤 1** - 应用程序安装在端口 `8080` 上，`Burp` 安装在端口 `8181` 上，如下所示。启动 `Burp suite` 并进行以下设置，以便在端口 `8181` 中启动它，如下所示。

![BURP 套件下载。](img/bf50e8bcdf9e1184722e5e11699482b1.png)

**步骤 2** - 我们应该确保 `Burp` 正在侦听安装应用程序的端口#`8080`，以便 `Burp` 套件可以拦截流量。此设置应在 `Burp Suite` 的范围选项卡上完成，如下所示。

![BURP 套件下载。](img/74ba94018f5810e9f19af42dcb6913a0.png)

**步骤 3** - 然后进行浏览器代理设置以侦听端口 `8181`（`Burp Suite` 端口）。因此，我们配置了 Web 代理来拦截客户端（浏览器）和服务器（Web 服务器）之间的流量，如下所示 -

![BURP 套件下载。](img/644ac08cdf0391685356b3492e343555.png)

**步骤 4** - 配置快照如下所示，并借助简单的工作流程图，如下所示

![BURP 套件下载。](img/7346296e8952ae92bdee6dc007bf83b9.png)