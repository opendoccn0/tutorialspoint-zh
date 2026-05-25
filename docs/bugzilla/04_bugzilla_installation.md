# Bugzilla - 安装

* * *

Bugzilla GIT 网站是获取 Bugzilla 的最佳方式。从网站下载并安装 GIT - [https://git-scm.com/download](https://git-scm.com/download)并运行它。

```
git clone --branch release-X.X-stable https://github.com/bugzilla/bugzilla 
C:\bugzilla 

```

其中，“XX”是Bugzilla稳定版本的2位版本号（例如5.0）

下载 Bugzilla 的另一种方法是从以下链接 - [https://www.bugzilla.org/download/](https://www.bugzilla.org/download/)并向下移动到“稳定版本”部分，然后从列表中选择最新版本，如以下屏幕截图所示。单击下载 Bugzilla 5.0.3。

![稳定发布](img/24004a43532b197a9c122f2dcf85590e.png)

Bugzilla 以“tarball”（.tar.gz 扩展名）形式出现，任何有能力的 Windows 归档工具都应该能够打开它。

![打开 Bugzilla](img/67be8a4fcf13aa3d981f13f6340dcb33.png)

## PERL 模块

Bugzilla 需要安装许多 Perl 模块。其中一些是强制性的，而另一些则可以启用附加功能，是可选的。

在**ActivePerl中，这些模块在****ActiveState**存储库中可用，并与 ppm 工具一起安装。可以在命令行上使用它，也可以只输入**ppm**，用户就会得到一个 GUI。

使用以下命令安装以下必需模块。

```
ppm install <modulename> 

```

下面描述了一些最重要的 PERL 模块。

*   **CGI.pm** - 它是一个广泛使用的 Perl 模块，用于对 CGI（通用网关接口）Web 应用程序进行编程。它有助于提供一致的 API 来接收和处理用户输入。

*   **Digest-SHA** - Digest-SHA1 模块允许您在 Perl 程序中使用 NIST SHA-1 消息摘要算法。该算法将任意长度的消息作为输入，并生成输入的 160 位“指纹”或“消息摘要”作为输出。

*   **TimeDate** - TimeDate 是一个用于表示时间/日期组合的类，并且是 Perl TimeDate 项目的一部分。

*   **DateTime** - DateTime 是一个用于表示日期/时间组合的类，并且是 Perl DateTime 项目的一部分。

*   **DateTime-TimeZone** - 此类是所有时区对象的基类。时区在内部表示为一组观测值，每个观测值描述给定时间段内与 GMT 的偏移量。

*   **DBI** - 它是 Perl 的标准数据库接口模块。它定义了一组方法、变量和约定，提供独立于实际使用的数据库的一致数据库接口。

*   **Template-Toolkit** - Template Toolkit 是 Perl 模块的集合，它实现了快速、灵活、强大且可扩展的模板处理系统。它可用于处理任何类型的文本文档，并且与输入无关。

*   **Email-Sender** - Email-Sender 取代了旧的且有问题的电子邮件发送库，该库在处理简单的电子邮件发送任务方面做得不错，但由于多种原因它不适合认真使用。

*   **Email-MIME** - 这是 Email-Simple 模块的扩展。它主要用于处理 MIME 编码的消息。它将消息作为字符串，将其拆分为其组成部分，并允许您访问消息的不同部分。

*   **URI** - 统一资源标识符是标识抽象或物理资源的紧凑字符串。URI 可以进一步分类为统一资源定位符 (URL) 或统一资源名称 (URN)。

*   **List-MoreUtils** - 它在列表上提供了一些琐碎但常用的功能，这些功能不会进入 List-Util 模块。

*   **Math-Random-ISAAC** - ISAAC（间接、移位、累加、加法和计数）算法旨在获取一些种子信息并产生看似随机的结果作为输出。

*   **File-Slurp** - 该模块提供了 subs，允许您通过一个简单的调用来读取或写入文件。它们设计简单，具有灵活的方式来传入或获取文件内容，并且非常高效。

*   **JSON-XS** - 该模块将 Perl 数据结构转换为 JSON，反之亦然。JSON-XS 的主要目标是正确，次要目标是快速。

*   **Win32** - Win32 模块包含访问 Win32 API 的函数。

*   **Win32-API** - 使用此模块，您可以从 Win32 的动态链接库 (DLL) 导入和调用任意函数，而无需编写 XS 扩展。

*   **DateTime-TimeZone-Local-Win32** - 该模块提供了确定 Windows 平台上本地时区的方法。

以下模块启用各种可选的 Bugzilla 功能；尝试根据您的要求安装这些 -

*   **GD** - 仅当您需要图形报告时才需要 GD 模块。

*   **图表**- 仅当您需要图形报告作为 GD 模块时才需要此模块。

*   **Template-GD** - 该模块具有模板插件的模板工具包。

*   **GDTextUtil** - 该模块具有与 GD 一起使用的文本实用程序。

*   **GDGraph** - 它是一个 Perl5 模块，用于使用 GD 模块创建图表。

*   **MIME-tools** - MIME-tools 是 Perl5 MIME 模块的集合，用于解析、解码和生成单部分或多部分（甚至嵌套多部分）MIME 消息。

*   **libwww-perl** - Perl 的万维网库也称为 libwww-perl。它是一组 Perl 模块，使 Perl 编程可以轻松访问向万维网发送请求。

*   **XML-Twig** - 它是一个 Perl 模块，用于有效处理 XML 文档。该模块为文档提供了面向树的接口，同时仍然允许处理任何大小的文档。

*   **PatchReader** - 该模块具有各种实用程序来读取和操作补丁和 CVS。

*   **perl-ldap** - 它是为 Perl 程序实现 LDAP 服务 API 的模块集合。该模块可用于搜索目录或执行维护功能，例如添加、删除或修改条目。

*   **Authen-SASL** - 该模块提供了一个所有协议都应该能够共享的实现框架。

*   **Net-SMTP-SSL** - 该模块为 Net-SMTP 1.04 提供 SSL 支持

*   **RadiusPerl** - 该模块提供简单的 Radius 客户端设施。

*   **SOAP-Lite** - 该模块是 Perl 模块的集合，它为客户端和服务器端的简单对象访问协议 (SOAP) 提供简单且轻量级的接口。

*   **XMLRPC-Lite** - 这个 Perl 模块为客户端和服务器端的 XML-RPC 协议提供了一个简单的接口。

*   **JSON-RPC** - 一组实现 JSON RPC 2.0 协议的模块。

*   **Test-Taint** - 该模块具有测试污染的工具。

*   **HTML-Parser** - 该模块定义了一个 HTMLParser 类，它作为解析 HTML 和 XHTML 格式的文本文件的基础。

*   **HTML-Scrubber** - 该模块有助于以可靠且灵活的方式清理或清理 html 输入。

*   **Encode** - 该模块提供 Perl 字符串和系统其余部分之间的接口。

*   **Encode-Detect** - 该模块是一个 Encode-Encoding 子类，用于检测数据的编码。

*   **电子邮件回复**- 该模块有助于回复电子邮件或消息。

*   **HTML-FormatText-WithLinks** - 该模块采用 HTML 并将其转换为纯文本，但将 HTML 中的所有链接打印为脚注。

*   **TheSchwartz** - 该模块是一个可靠的作业队列系统。

*   **Daemon-Generic** - 该模块提供了一个用于启动、停止、重新配置类似守护程序的程序的框架。

*   **mod_perl** - 该模块有助于将 Perl 解释器嵌入到 Apache 服务器中。

*   **Apache-SizeLimit** - 该模块允许您终止 Apache httpd 进程（如果它们变得太大）。

*   **File-MimeInfo** - 该模块用于确定文件的 mime 类型。

*   **IO-stringy** - 该工具包主要提供用于在普通文件句柄以外的事物上执行传统和面向对象（i/o）的模块。

*   **Cache-Memcached** - 该模块是内存缓存守护进程（memcached）的客户端库。

*   **Text-Markdown** - 该模块是一个文本到 HTML 过滤器；它将易于阅读/易于编写的结构化文本格式转换为 HTML。

*   **File-Copy-Recursive** - 该模块是用于递归复制文件和目录的 Perl 扩展。

在 Strawberry Perl 中，使用**cpanm**脚本安装模块。一些最重要的模块已经默认安装。其余的可以使用以下命令安装 -

```
cpanm -l local <modulename>

```

**使用checksetup.pl**命令将显示要安装的模块列表。