# JSP - 快速指南

# JSP - 概述

## 什么是 JavaServer Pages？

JavaServer Pages (JSP) 是一种用于开发支持动态内容的网页的技术。这有助于开发人员通过使用特殊的 JSP 标记在 HTML 页面中插入 java 代码，其中大多数标记以 `<%` 开头并以 `%>` 结尾。

JavaServer Pages 组件是一种 Java servlet，旨在履行 Java Web 应用程序用户界面的角色。Web 开发人员将 JSP 编写为文本文件，其中组合了 HTML 或 XHTML 代码、XML 元素以及嵌入式 JSP 操作和命令。

使用 JSP，您可以通过网页表单收集用户的输入，显示来自数据库或其他源的记录，并动态创建网页。

JSP 标签可用于多种目的，例如从数据库检索信息或注册用户首选项、访问 JavaBeans 组件、在页面之间传递控制以及在请求、页面等之间共享信息。

## 为什么使用 JSP？

JavaServer Pages 通常与使用通用网关接口 (CGI) 实现的程序具有相同的用途。但与 CGI 相比，JSP 具有几个优点。

*   性能显着提高，因为 JSP 允许在 HTML 页面本身中嵌入动态元素，而不是使用单独的 CGI 文件。
*   JSP 总是在被服务器处理之前进行编译，这与 CGI/Perl 不同，CGI/Perl 需要服务器在每次请求页面时加载解释器和目标脚本。
*   JavaServer Pages 构建在 Java Servlet API 之上，因此与 Servlet 一样，JSP 也可以访问所有强大的企业 Java API，包括 `JDBC`、`JNDI`、`EJB`、`JAXP` 等。
*   JSP 页面可以与处理业务逻辑的 servlet 结合使用，该模型由 Java servlet 模板引擎支持。

最后，JSP 是 Java EE 的一个组成部分，Java EE 是企业级应用程序的完整平台。这意味着 JSP 可以在最简单的应用程序到最复杂和要求最高的应用程序中发挥作用。

## JSP的优点

下表列出了使用 JSP 相对于其他技术的其他优点 -

### 与 Active Server Pages (ASP) 对比

JSP 的优点是双重的。首先，动态部分是用Java编写的，而不是Visual Basic或其他MS特定语言，因此它更强大且更易于使用。其次，它可以移植到其他操作系统和非 Microsoft Web 服务器。

### 与纯 Servlet 对比

编写（和修改！）常规 HTML 比使用大量 `println` 语句生成 HTML 更方便。

### 与服务器端包含 (SSI) 的比较

SSI 实际上只是用于简单的包含，而不是用于使用表单数据、建立数据库连接等的“真实”程序。

### 与 JavaScript

JavaScript 可以在客户端动态生成 HTML，但很难与 Web 服务器交互来执行数据库访问和图像处理等复杂任务。

### 与静态 HTML

当然，常规 HTML 不能包含动态信息。

## 下一步是什么？

我将逐步指导您设置环境以开始使用 JSP。我假设您对 Java 编程有很好的实践经验，可以继续学习 JSP。

如果您不了解 Java 编程语言，那么我们建议您通过我们的[Java 教程](/java/index.htm "Java教程")来了解 Java 编程。

# JSP - 环境设置

开发环境是您开发 JSP 程序、测试它们并最终运行它们的地方。

本教程将指导您设置 JSP 开发环境，其中涉及以下步骤 -

## 设置Java开发工具包

此步骤涉及下载 Java 软件开发工具包 (SDK) 的实现并适当设置 `PATH` 环境变量。

您可以从 Oracle 的 Java 站点 - [Java SE 下载](https://www.oracle.com/technetwork/java/javase/downloads/index.html)下载 SDK 。

下载 Java 实现后，请按照给定的说明进行安装和配置设置。最后设置 `PATH` 和 `JAVA_HOME` 环境变量以引用包含 `java` 和 `javac` 的目录，通常分别为 `java_install_dir/bin` 和 `java_install_dir`。

如果您运行的是 Windows 并将 SDK 安装在 `C:\jdk1.5.0_20` 中，则需要在 `C:\autoexec.bat` 文件中添加以下行。

```
set PATH = C:\jdk1.5.0_20\bin;%PATH%
set JAVA_HOME = C:\jdk1.5.0_20
```

或者，在 `Windows NT/2000/XP` 上，您也可以右键单击“我的电脑”，选择“属性”，然后选择“高级”，最后选择“环境变量”。然后，您将更新 `PATH` 值并按“确定”按钮。

在 Unix（Solaris、Linux 等）上，如果 SDK 安装在 `/usr/local/jdk1.5.0_20` 并且您使用 C shell，则将以下内容放入 `.cshrc` 文件中。

```
setenv PATH /usr/local/jdk1.5.0_20/bin:$PATH
setenv JAVA_HOME /usr/local/jdk1.5.0_20
```

或者，如果您使用 `Borland JBuilder`、`Eclipse`、`IntelliJ IDEA` 或 `Sun ONE Studio` 等集成开发环境 (IDE)，请编译并运行一个简单的程序以确认 IDE 知道您安装 Java 的位置。

## 设置 Web 服务器：Tomcat

市场上有许多支持 JavaServer Pages 和 Servlet 开发的 Web 服务器。一些 Web 服务器可以免费下载，Tomcat 就是其中之一。

Apache Tomcat 是 JavaServer Pages 和 Servlet 技术的开源软件实现，可以充当测试 JSP 和 Servlet 的独立服务器，并且可以与 Apache Web Server 集成。以下是在您的计算机上设置 Tomcat 的步骤 -

*   从 [https://tomcat.apache.org/](https://tomcat.apache.org/) 下载最新版本的 Tomcat 。
*   下载安装后，将二进制发行版解压到一个方便的位置。例如，在Windows 上的 `C:\apache-tomcat-5.5.29` 中，或在 Linux/Unix 上的 `/usr/local/apache-tomcat-5.5.29` 中，并创建指向这些位置的 `CATALINA_HOME` 环境变量。

Tomcat 可以通过在 Windows 机器上执行以下命令来启动 -

```
%CATALINA_HOME%\bin\startup.bat
or
C:\apache-tomcat-5.5.29\bin\startup.bat
```

Tomcat 可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来启动 -

```
$CATALINA_HOME/bin/startup.sh
or
/usr/local/apache-tomcat-5.5.29/bin/startup.sh
```

成功启动后，可以通过访问 `http://localhost:8080/` 来使用 Tomcat 附带的默认 Web 应用程序。

执行后，您将收到以下输出 -

![雄猫主页](img/1ea550268f56d5cf3ccb3cbca79191cc.png)

有关配置和运行 Tomcat 的更多信息可以在此处包含的文档以及 Tomcat 网站上找到 - [https://tomcat.apache.org/](https://tomcat.apache.org/)。

可以通过在 Windows 计算机上执行以下命令来停止 Tomcat -

```
%CATALINA_HOME%\bin\shutdown
or
C:\apache-tomcat-5.5.29\bin\shutdown
```

可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来停止 Tomcat -

```
$CATALINA_HOME/bin/shutdown.sh
or
/usr/local/apache-tomcat-5.5.29/bin/shutdown.sh
```

## 设置 CLASSPATH

由于 servlet 不是 Java Platform, Standard Edition 的一部分，因此您必须向编译器标识 servlet 类。

如果您运行的是 Windows，则需要将以下行放入 `C:\autoexec.bat` 文件中。

```
set CATALINA = C:\apache-tomcat-5.5.29
set CLASSPATH = %CATALINA%\common\lib\jsp-api.jar;%CLASSPATH%
```

或者，在 `Windows NT/2000/XP` 上，您也可以右键单击“我的电脑”，选择“属性”，然后选择“高级”，然后选择“环境变量”。然后，您将更新 `CLASSPATH` 值并按“确定”按钮。

在 Unix（Solaris、Linux 等）上，如果您使用 C shell，则应将以下几行放入 `.cshrc` 文件中。

```
setenv CATALINA = /usr/local/apache-tomcat-5.5.29
setenv CLASSPATH $CATALINA/common/lib/jsp-api.jar:$CLASSPATH
```

**注意** - 假设您的开发目录是 `C:\JSPDev` (Windows) 或 `/usr/JSPDev` (Unix)，那么您还需要在 `CLASSPATH` 中添加这些目录。

# JSP-架构

Web服务器需要JSP引擎，即处理JSP页面的容器。JSP容器负责拦截JSP页面的请求。本教程利用Apache内置的JSP容器来支持JSP页面开发。

JSP 容器与Web 服务器一起提供JSP 所需的运行时环境和其他服务。它知道如何理解 JSP 中的特殊元素。

下图显示了 JSP 容器和 JSP 文件在 Web 应用程序中的位置。

![JSP架构](img/2d8892e11db79f52c791e89954991922.png)

## JSP处理

以下步骤解释了 Web 服务器如何使用 JSP 创建网页 -

*   与普通页面一样，您的浏览器会向 Web 服务器发送 HTTP 请求。
*   Web 服务器识别出该 HTTP 请求是针对 JSP 页面的，并将其转发到 JSP 引擎。这是通过使用以 `.jsp` 而不是 `.html` 结尾的 URL 或 JSP 页面来完成的。
*   JSP 引擎从磁盘加载 JSP 页面并将其转换为 servlet 内容。这种转换非常简单，其中所有模板文本都转换为 `println( )` 语句，所有 JSP 元素都转换为 Java 代码。这段代码实现了页面相应的动态Behave。
*   JSP 引擎将 Servlet 编译为可执行类，并将原始请求转发给 Servlet 引擎。
*   Web 服务器的一部分（称为 servlet 引擎）加载 Servlet 类并执行它。在执行期间，Servlet 会生成 HTML 格式的输出。Servlet 引擎在 HTTP 响应中进一步将输出传递到 Web 服务器。
*   Web 服务器将 HTTP 响应以静态 HTML 内容转发到您的浏览器。
*   最后，Web 浏览器处理 HTTP 响应中动态生成的 HTML 页面，就像处理静态页面一样。

所有上述步骤都可以在下图中看到 -

![JSP处理](img/74977042ff5adce723055bc693bf8703.png)

通常，JSP 引擎会检查 JSP 文件的 servlet 是否已存在以及 JSP 上的修改日期是否早于 servlet。如果 JSP 比其生成的 servlet 旧，则 JSP 容器假定 JSP 没有更改，并且生成的 servlet 仍然与 JSP 的内容匹配。这使得该过程比其他脚本语言（例如 PHP）更高效，因此速度更快。

因此，在某种程度上，JSP 页面实际上只是编写 servlet 的另一种方法，而无需成为 Java 编程高手。除了转换阶段之外，JSP 页面的处理方式与常规 servlet 完全相同。

# JSP-生命周期

在本章中，我们将讨论 JSP 的生命周期。理解 JSP 底层功能的关键是理解它们遵循的简单生命周期。

JSP 生命周期定义为从创建到销毁的过程。这类似于 servlet 生命周期，但需要一个额外的步骤将 JSP 编译为 servlet。

## JSP 遵循的路径

以下是 JSP 遵循的路径 -

*   汇编
*   初始化
*   执行
*   清理

JSP 生命周期的四个主要阶段与 Servlet 生命周期非常相似。下面描述了四个阶段 -

![JSP 生命周期](img/78009f973b28b60057bea336796e9c3f.png)

## JSP编译

当浏览器请求 JSP 时，JSP 引擎首先检查是否需要编译该页面。如果页面从未被编译过，或者 JSP 自上次编译以来已被修改，则 JSP 引擎将编译该页面。

编译过程涉及三个步骤 -

*   解析 JSP。
*   将 JSP 转变为 servlet。
*   编译 servlet。

## JSP初始化

当容器加载 JSP 时，它会在服务任何请求之前调用 `jspInit()` 方法。如果您需要执行 JSP 特定的初始化，请重写 `jspInit()` 方法 -

```
public void jspInit(){
   // Initialization code...
}
```

通常，初始化仅执行一次，并且与 servlet init 方法一样，您通常会在 jspInit 方法中初始化数据库连接、打开文件并创建查找表。

## JSP执行

JSP 生命周期的此阶段代表与请求的所有交互，直到 JSP 被销毁。

每当浏览器请求 JSP 并且页面已加载并初始化时，JSP 引擎就会调用JSP 中的 `_jspService()` 方法。

`_jspService()` 方法采用 `HttpServletRequest` 和 `HttpServletResponse` 作为其参数，如下所示 -

```
void _jspService(HttpServletRequest request, HttpServletResponse response) {
   // Service handling code...
}
```

JSP 的 `_jspService()` 方法是根据请求调用的。它负责生成该请求的响应，并且该方法还负责生成对所有七个 HTTP 方法（即 `GET`、`POST`、`DELETE` 等）的响应。

## JSP 清理

JSP 生命周期的销毁阶段表示 JSP 不再被容器使用。

`jspDestroy()` 方法在 JSP 中相当于 Servlet 的 destroy 方法。当您需要执行任何清理（例如释放数据库连接或关闭打开的文件）时，重写 `jspDestroy`。

`jspDestroy()` 方法具有以下形式 -

```
public void jspDestroy() {
   // Your cleanup code goes here.
}
```

# JSP - 语法

在本章中，我们将讨论 JSP 中的语法。我们将了解 JSP 开发中涉及的简单语法（即元素）的基本使用。

## JSP 的要素

JSP 的元素描述如下 -

### 小脚本

scriptlet 可以包含任意数量的 JAVA 语言语句、变量或方法声明或在页面脚本语言中有效的表达式。

以下是 Scriptlet 的语法 -

```
<% code fragment %>
```

您可以编写与上述语法等效的 XML，如下所示 -

```
<jsp:scriptlet>
   code fragment
</jsp:scriptlet>
```

您编写的任何文本、HTML 标记或 JSP 元素都必须位于 scriptlet 之外。以下是 JSP 的第一个简单示例 -

```
<html>
   <head><title>Hello World</title></head>
   <body>
      Hello World!<br/>
      <%
         out.println("Your IP address is " + request.getRemoteAddr());
      %>
   </body>
</html>
```

**注意** - 假设 Apache Tomcat 安装在 `C:\apache-tomcat-7.0.2` 中，并且您的环境是按照环境设置教程设置的。

让我们将上面的代码保留在JSP文件 `hello.jsp` 中，并将该文件放在 `C:\apache-tomcat7.0.2\webapps\ROOT` 目录中。使用 URL `http://localhost:8080/hello.jsp` 浏览相同的内容。上面的代码将生成以下结果 -

![你好世界](img/019b586face243dbb06b6decb473ac9e.png)

### JSP 声明

声明声明一个或多个变量或方法，您可以稍后在 JSP 文件中的 Java 代码中使用这些变量或方法。在 JSP 文件中使用变量或方法之前必须声明它。

以下是 JSP 声明的语法 -

```
<%! declaration; [ declaration; ]+ ... %>
```

您可以编写与上述语法等效的 XML，如下所示 -

```
<jsp:declaration>
   code fragment
</jsp:declaration>
```

以下是 JSP 声明的示例 -

```
<%! int i = 0; %> 
<%! int a, b, c; %> 
<%! Circle a = new Circle(2.0); %> 
```

### JSP表达式

JSP 表达式元素包含一个脚本语言表达式，该表达式将被计算、转换为字符串并插入到 JSP 文件中该表达式出现的位置。

由于表达式的值会转换为字符串，因此您可以在 JSP 文件中的一行文本中使用表达式，无论它是否用 HTML 标记。

表达式元素可以包含根据 Java 语言规范有效的任何表达式，但不能使用分号来结束表达式。

以下是 JSP 表达式的语法 -
```
<%= expression %>
```

您可以编写与上述语法等效的 XML，如下所示 -
```
<jsp:expression>
   expression
</jsp:expression>
```

以下示例显示了 JSP 表达式 -
```
<html> 
   <head><title>A Comment Test</title></head> 
   <body>
      <p>Today's date: <%= (new java.util.Date()).toLocaleString()%></p>
   </body> 
</html> 
```

上面的代码将生成以下结果 -
```
Today's date: 11-Sep-2010 21:24:25
```

### JSP 评论

JSP 注释标记 JSP 容器应忽略的文本或语句。当您想要隐藏或“注释掉”JSP 页面的一部分时，JSP 注释非常有用。

以下是 JSP 注释的语法 -
```
<%-- This is JSP comment --%>
```

以下示例显示了 JSP 注释 -
```
<html> 
   <head><title>A Comment Test</title></head> 
   <body> 
      <h2>A Test of Comments</h2> 
      <%-- This comment will not be visible in the page source --%> 
   </body> 
</html> 
```

上面的代码将生成以下结果 -
```
A Test of Comments  
```

您可以在各种情况下使用少量特殊结构来插入本来会被特殊处理的注释或字符。这是一个总结 -

| 编号 | 语法和目的 |
| --- | --- |
| 1 | `<%-- 注释 --%>` JSP 注释。被 JSP 引擎忽略。 |
| 2 | `<!-- 评论 -->` HTML 注释。被浏览器忽略。 |
| 3 | `<\%` 表示静态 `<%` 文字。 |
| 4 | `%\>` 表示静态 `%>` 文字。 |
| 5 | `\'` 使用单引号的属性中的单引号。 |
| 6 | `\"` 使用双引号的属性中的双引号。 |

### JSP 指令

JSP 指令影响 servlet 类的整体结构。它通常具有以下形式 -
```
<%@ directive attribute="value" %>
```

指令标签分为三种类型 -

| 编号 | 指令和说明 |
| --- | --- |
| 1 | `<%@ 页 ... %>` 定义与页面相关的属性，例如脚本语言、错误页面和缓冲要求。 |
| 2 | `<%@ 包括...%>` 包括翻译阶段的文件。 |
| 3 | `<%@ 标签库 ... %>` 声明一个标签库，包含页面中使用的自定义操作 |

[我们将在单独的章节JSP - 指令](/jsp/jsp_directives.htm)中解释 JSP 指令

### JSP 操作

JSP 操作使用XML 语法中的`构造`来控制 servlet 引擎的Behave。您可以动态插入文件、重用 JavaBeans 组件、将用户转发到另一个页面或为 Java 插件生成 HTML。

Action 元素只有一种语法，因为它符合 XML 标准 -
```
<jsp:action_name attribute="value" />
```

动作元素基本上是预定义的函数。下表列出了可用的 JSP 操作 -

| 编号 | 语法和目的 |
| --- | --- |
| 1 | `jsp：包含` 请求页面时包含一个文件。 |
| 2 | `jsp:useBean` 查找或实例化 JavaBean。 |
| 3 | `jsp:设置属性` 设置 JavaBean 的属性。 |
| 4 | `jsp:获取属性` 将 JavaBean 的属性插入到输出中。 |
| 5 | `jsp：转发` 将请求者转发到新页面。 |
| 6 | `jsp：插件` 生成特定于浏览器的代码，为 Java 插件创建 OBJECT 或 EMBED 标记。 |
| 7 | `jsp：元素` 动态定义 XML 元素。 |
| 8 | `jsp:属性` 定义动态定义的 XML 元素的属性。 |
| 9 | `jsp：正文` 定义动态定义的 XML 元素的主体。 |
| 10 | `jsp：文本` 用于在 JSP 页面和文档中编写模板文本。 |

我们将在单独的章节中解释 JSP 操作[JSP - 操作](/jsp/jsp_actions.htm)

### JSP 隐式对象

JSP 支持九个自动定义的变量，也称为隐式对象。这些变量是 -

| 编号 | 对象及描述 |
| --- | --- |
| 1 | `要求` 这是与请求关联的`HttpServletRequest对象。` |
| 2 | `回复` 这是与客户端响应关联的`HttpServletResponse对象。` |
| 3 | `出去` 这是用于将输出发送到客户端的`PrintWriter对象。` |
| 4 | `会议` 这是与请求关联的`HttpSession对象。` |
| 5 | `应用` 这是与应用程序上下文关联的`ServletContext对象。` |
| 6 | `配置` 这是与页面关联的`ServletConfig对象。` |
| 7 | `页面上下文` 这封装了服务器特定功能的使用，例如更高性能的`JspWriters`。 |
| 8 | `页` 这只是`this`的同义词，用于调用翻译后的 servlet 类定义的方法。 |
| 9 | `例外` `Exception`对象允许指定的JSP访问异常数据。 |

[我们将在单独的一章“JSP - 隐式对象”](/jsp/jsp_implicit_objects.htm)中解释 JSP 隐式对象。

### 控制流语句

您可以在 JSP 编程中使用 Java 的所有 API 和构建块，包括决策语句、循环等。

### 决策声明

`if ...else`块开始时与普通 Scriptlet 类似，但 Scriptlet 在每一行处关闭，并在 Scriptlet 标记之间包含 HTML 文本。
```
<%! int day = 3; %> 
<html> 
   <head><title>IF...ELSE Example</title></head> 
   <body>
      <% if (day == 1 || day == 7) { %>
         <p> Today is weekend</p>
      <% } else { %>
         <p> Today is not weekend</p>
      <% } %>
   </body> 
</html> 
```

上面的代码将生成以下结果 -
```
Today is not weekend
```

现在看看下面的`switch...case`块，它使用`out.println()`和 Scriptletas 内部编写得有点不同-
```
<%! int day = 3; %> 
<html> 
   <head><title>SWITCH...CASE Example</title></head> 
   <body>
      <% 
         switch(day) {
            case 0:
               out.println("It\'s Sunday.");
               break;
            case 1:
               out.println("It\'s Monday.");
               break;
            case 2:
               out.println("It\'s Tuesday.");
               break;
            case 3:
               out.println("It\'s Wednesday.");
               break;
            case 4:
               out.println("It\'s Thursday.");
               break;
            case 5:
               out.println("It\'s Friday.");
               break;
            default:
               out.println("It's Saturday.");
         }
      %>
   </body> 
</html> 
```

上面的代码将生成以下结果 -
```
It's Wednesday.
```

### 循环语句

您还可以在 JSP 编程中使用 Java 中三种基本类型的循环块：`for、while 和 do…while`块。

让我们看一下下面的`for`循环示例 -
```
<%! int fontSize; %> 
<html> 
   <head><title>FOR LOOP Example</title></head> 
   <body>
      <%for ( fontSize = 1; fontSize <= 3; fontSize++){ %>
         <font color = "green" size = "<%= fontSize %>">
            JSP Tutorial
      </font><br />
      <%}%>
   </body> 
</html> 
```

上面的代码将生成以下结果 -
```
   JSP Tutorial
   JSP Tutorial
   JSP Tutorial
```

上面的例子可以使用`while`循环编写如下 -
```
<%! int fontSize; %> 
<html> 
   <head><title>WHILE LOOP Example</title></head> 
   <body>
      <%while ( fontSize <= 3){ %>
         <font color = "green" size = "<%= fontSize %>">
            JSP Tutorial
         </font><br />
         <%fontSize++;%>
      <%}%>
   </body> 
</html> 
```

上面的代码将生成以下结果 -
```
   JSP Tutorial
   JSP Tutorial
   JSP Tutorial
```

### JSP 操作符

JSP 支持Java 支持的所有逻辑和算术运算符。下表列出了所有优先级最高的运算符出现在表的顶部，优先级最低的运算符出现在底部。

在表达式中，将首先计算优先级较高的运算符。

| 类别 | 操作员 | 关联性 |
| --- | --- | --- |
| 后缀 | `() [] 。`（点运算符） | 左到右 |
| 一元 | `++ - - ！〜` | 右到左 |
| 乘法 | `* / %` | 左到右 |
| 添加剂 | `+ -` | 左到右 |
| 转移 | `>> >>> <<` | 左到右 |
| 关系型 | `> >= < <=` | 左到右 |
| 平等 | `==！=` | 左到右 |
| 按位与 | `&` | 左到右 |
| 按位异或 | `^` | 左到右 |
| 按位或 | `&#124;` | 左到右 |
| 逻辑与 | `&&` | 左到右 |
| 逻辑或 | `&#124;&#124;` | 左到右 |
| 有条件的 | `？：` | 右到左 |
| 任务 | `= += -= *= /= %= >>= <<= &= ^= &#124;=` | 右到左 |
| 逗号 | `,` | 左到右 |

### JSP 文字

JSP 表达式语言定义了以下文字 -

*   `布尔值` - true 和 false
*   `整数` - 如 Java 中所示
*   `浮点` - 如 Java 中
*   `字符串` - 带单引号和双引号；" 转义为 `\"`，' 转义为 `\'`，\ 转义为 `\\`。
*   `空` - 空

# JSP - 指令

在本章中，我们将讨论 JSP 中的指令。这些指令向容器提供方向和指令，告诉它如何处理 JSP 处理的某些方面。

JSP 指令影响 servlet 类的整体结构。它通常具有以下形式 -
```
<%@ directive attribute = "value" %>
```

指令可以具有许多属性，您可以将它们列为键值对并用逗号分隔。

`@` 符号和指令名称之间以及最后一个属性和结束的 `%>` 之间的空格是可选的。

指令标签分为三种类型 -

| 编号 | 指令和说明 |
| --- | --- |
| 1 | `<%@ 页 ... %>` 定义与页面相关的属性，例如脚本语言、错误页面和缓冲要求。 |
| 2 | `<%@ 包括...%>` 包括翻译阶段的文件。 |
| 3 | `<%@ 标签库 ... %>` 声明一个标签库，包含页面中使用的自定义操作 |

## JSP - 页面指令

`page`指令用于向容器提供指令。这些指令与当前 JSP 页面有关。您可以在 JSP 页面中的任何位置编写页面指令。按照惯例，页面指令在 JSP 页面的顶部进行编码。

以下是页面指令的基本语法 -
```
<%@ page attribute = "value" %>
```

您可以编写与上述语法等效的 XML，如下所示 -
```
<jsp:directive.page attribute = "value" />
```

### 属性

下表列出了与页面指令相关的属性 -

| 编号 | 属性和目的 |
| --- | --- |
| 1 | `缓冲` 指定输出流的缓冲模型。 |
| 2 | `自动冲洗` 控制 servlet 输出缓冲区的Behave。 |
| 3 | `内容类型` 定义字符编码方案。 |
| 4 | `错误页` 定义报告 Java 未经检查的运行时异常的另一个 JSP 的 URL。 |
| 5 | `是错误页面` 指示此 JSP 页面是否是由另一个 JSP 页面的 errorPage 属性指定的 URL。 |
| 6 | `延伸` 指定生成的 servlet 必须扩展的超类。 |
| 7 | `进口` 指定在 JSP 中使用的包或类的列表，就像 Java import 语句对 Java 类所做的那样。 |
| 8 | `信息` 定义可以使用 servlet 的`getServletInfo()`方法访问的字符串。 |
| 9 | `线程安全` 定义生成的 servlet 的线程模型。 |
| 10 | `语言` 定义 JSP 页面中使用的编程语言。 |
| 11 | `会议` 指定 JSP 页面是否参与 HTTP 会话 |
| 12 | `被忽略` 指定是否忽略 JSP 页面中的 EL 表达式。 |
| 13 | `是否启用脚本` 确定是否允许使用脚本元素。 |

[在页面指令](/jsp/page_directive.htm)中查看与所有上述属性相关的更多详细信息。

## 包含指令

`include`指令用于在翻译阶段包含文件。该指令告诉容器在转换阶段将其他外部文件的内容与当前 JSP 合并。您可以在 JSP 页面中的任何位置编写`包含指令。`

该指令的一般使用形式如下 -
```
<%@ include file = "relative url" >
```

include 指令中的文件名实际上是一个相对 URL。如果您只指定一个没有关联路径的文件名，JSP 编译器会假定该文件与您的 JSP 位于同一目录中。

您可以编写与上述语法等效的 XML，如下所示 -
```
<jsp:directive.include file = "relative url" />
```

有关包含指令的更多详细信息，请检查[包含指令](/jsp/include_directive.htm)。

## taglib 指令

JavaServer Pages API 允许您定义类似于 HTML 或 XML 标签的自定义 JSP 标签，而标签库是一组实现自定义Behave的用户定义标签。

`taglib`指令声明您的 JSP 页面使用一组自定义标记，标识库的位置，并提供用于识别 JSP 页面中的自定义标记的方法**。**

taglib 指令遵循下面给出的语法 -
```
<%@ taglib uri="uri" prefix = "prefixOfTag" >
```

这里，`uri`属性值解析为容器理解的位置，并且`prefix`属性通知容器哪些标记位是自定义操作。

您可以编写与上述语法等效的 XML，如下所示 -
```
<jsp:directive.taglib uri = "uri" prefix = "prefixOfTag" />
```

有关 taglib 指令的更多详细信息，请查看[Taglib 指令](/jsp/taglib_directive.htm)。

# JSP - 操作

在本章中，我们将讨论 JSP 中的操作。这些操作使用 XML 语法中的构造来控制 servlet 引擎的`Behave`。您可以动态插入文件、重用`JavaBeans`组件、将用户转发到另一个页面或为 Java 插件生成 HTML。

`Action`元素只有一种语法，因为它符合 XML 标准 -

```
<jsp:action_name attribute = "value" />
```

动作元素基本上是预定义的函数。下表列出了可用的 JSP 操作 -

| 编号 | 语法和目的 |
| --- | --- |
| 1 | `jsp:include`请求页面时包含一个文件。 |
| 2 | `jsp:useBean`查找或实例化`JavaBean`。 |
| 3 | `jsp:setProperty`设置`JavaBean`的属性。 |
| 4 | `jsp:getProperty`将`JavaBean`的属性插入到输出中。 |
| 5 | `jsp:forward`将请求者转发到新页面。 |
| 6 | `jsp:plugin`生成特定于浏览器的代码，为 Java 插件创建`OBJECT`或`EMBED`标记。 |
| 7 | `jsp:element`动态定义 XML 元素。 |
| 8 | `jsp:attribute`定义动态定义的 XML 元素的属性。 |
| 9 | `jsp:body`定义动态定义的 XML 元素的主体。 |
| 10 | `jsp:text`用于在 JSP 页面和文档中编写模板文本。 |

## 通用属性

有两个属性是所有`Action`元素共有的：`id`属性和`scope`属性。

### ID属性

`id`属性唯一标识`Action`元素，并允许在 JSP 页面内引用该操作。如果`Action`创建对象的实例，则可以使用`id`值通过隐式对象`PageContext`来引用它。

### 范围属性

该属性标识`Action`元素的生命周期。`id`属性和`scope`属性直接相关，因为`scope`属性决定了与`id`关联的对象的生命周期。`scope`属性有四个可能的值：`(a) page`、`(b) request`、`(c) session`和`(d) application`。

## `<jsp:include>` 操作

此操作允许您将文件插入正在生成的页面中。语法如下 -

```
<jsp:include page = "relative URL" flush = "true" />
```

与`include`指令在 JSP 页面转换为 servlet 时插入文件不同，此操作在请求页面时插入文件。

下表列出了与包含操作相关的属性 -

| 编号 | 属性及描述 |
| --- | --- |
| 1 | `page`要包含的页面的相对 URL。 |
| 2 | `flush`布尔属性确定所包含的资源在包含之前是否刷新其缓冲区。 |

### 例子

让我们定义以下两个文件`(a) date.jsp`和`(b) main.jsp`如下 -

**以下是`date.jsp`文件的内容-**

```
<p>Today's date: <%= (new java.util.Date()).toLocaleString()%></p>
```

**以下是`main.jsp`文件的内容-**

```
<html>
   <head>
      <title>The include Action Example</title>
   </head>

   <body>
      <center>
         <h2>The include action Example</h2>
         <jsp:include page = "date.jsp" flush = "true" />
      </center>
   </body>
</html>
```

现在让我们将所有这些文件保留在根目录中并尝试访问`main.jsp`。您将收到以下输出 -

```
## The include action Example

   Today's date: 12-Sep-2010 14:54:22
```

## `<jsp:useBean>` 操作

`useBean`操作非常通用。它首先使用`id`和`scope`变量搜索现有对象。如果未找到对象，它将尝试创建指定的对象。

加载 bean 最简单的方法如下 -

```
<jsp:useBean id = "name" class = "package.class" />
```

加载 bean 类后，您可以使用`jsp:setProperty`和`jsp:getProperty`操作来修改和检索 bean 属性。

下表列出了与`useBean`操作相关的属性 -

| 编号 | 属性及描述 |
| --- | --- |
| 1 | `class`指定 bean 的完整包名称。 |
| 2 | `type`指定将引用该对象的变量的类型。 |
| 3 | `beanName`给出由`java.beans.Beans`类的`instantiate()`方法指定的 bean 名称。 |

现在让我们讨论`jsp:setProperty`和`jsp:getProperty`操作，然后再给出与这些操作相关的有效示例。

## `<jsp:setProperty>` 操作

`setProperty`操作设置 Bean 的属性。在此操作之前必须先定义 Bean。使用`setProperty`操作有两种基本方法 -

您可以在`jsp:useBean`元素之后但在`jsp:useBean`元素之外使用`jsp:setProperty`，如下所示 -

```
<jsp:useBean id = "myName" ... />
...
<jsp:setProperty name = "myName" property = "someProperty" .../>
```

在这种情况下，无论是实例化新 bean 还是找到现有 bean，都会执行`jsp:setProperty`。

`jsp:setProperty`可以出现的第二个上下文是`jsp:useBean`元素的主体内部，如下所示 -

```
<jsp:useBean id = "myName" ... >
   ...
   <jsp:setProperty name = "myName" property = "someProperty" .../>
</jsp:useBean>
```

此处，仅当实例化新对象时才执行`jsp:setProperty`，而不是在找到现有对象时执行。

下表列出了与`setProperty`操作相关的属性-

| 编号 | 属性及描述 |
| --- | --- |
| 1 | `name`指定将设置其属性的 bean。该 Bean 必须已预先定义。 |
| 2 | `property`表示您要设置的属性。值“*”意味着名称与 bean 属性名称匹配的所有请求参数都将传递到适当的 setter 方法。 |
| 3 | `value`要分配给给定属性的值。如果参数值为空，或者参数不存在，`setProperty`操作将被忽略。 |
| 4 | `param`param 属性是属性要接收其值的请求参数的名称。您不能同时使用`value`和`param`，但两者都不使用是允许的。 |

## `<jsp:getProperty>` 操作

`getProperty`操作用于检索给定属性的值并将其转换为字符串，最后将其插入到输出中。

`getProperty`操作只有两个属性，这两个属性都是必需的。`getProperty`操作的语法如下 -

```
<jsp:useBean id = "myName" ... />
...
<jsp:getProperty name = "myName" property = "someProperty" .../>
```

下表列出了与`getProperty`操作关联的必需属性-

| 编号 | 属性及描述 |
| --- | --- |
| 1 | `name`具有要检索的属性的 Bean 的名称。该 Bean 必须已预先定义。 |
| 2 | `property`property 属性是要检索的 Bean 属性的名称。 |

### 例子

让我们定义一个将在我们的示例中进一步使用的测试 bean -

```
/* File: TestBean.java */
package action;

public class TestBean {
   private String message = "No message specified";

   public String getMessage() {
      return(message);
   }
   public void setMessage(String message) {
      this.message = message;
   }
}
```

将上述代码编译到生成的`TestBean.class`文件，并确保将`TestBean.class`复制到`C:\apache-tomcat-7.0.2\webapps\WEB-INF\classes\action`文件夹中，并且`CLASSPATH`变量也应该是设置到这个文件夹 -

现在在`main.jsp`文件中使用以下代码。这会加载 bean 并设置/获取一个简单的字符串参数 -

```
<html>

   <head>
      <title>Using JavaBeans in JSP</title>
   </head>

   <body>
      <center>
         <h2>Using JavaBeans in JSP</h2>
         <jsp:useBean id = "test" class = "action.TestBean" />
         <jsp:setProperty name = "test"  property = "message" 
            value = "Hello JSP..." />

         <p>Got message....</p>
         <jsp:getProperty name = "test" property = "message" />
      </center>
   </body>
</html>
```

现在让我们尝试访问`main.jsp`，它将显示以下结果 -

```
## Using JavaBeans in JSP

Got message....
Hello JSP...
```

## `<jsp:forward>` 操作

转发操作终止当前页面的操作，并将请求转发到另一个资源，例如静态页面、另一个 JSP 页面或 Java Servlet。

以下是`forward`操作的语法-

```
<jsp:forward page = "Relative URL" />
```

下表列出了与转发操作相关的必需属性 -

| 编号 | 属性及描述 |
| --- | --- |
| 1 | `page`应包含另一个资源（例如静态页面、另一个 JSP 页面或 Java Servlet）的相对 URL。 |

### 例子

让我们重用以下两个文件`(a) date.jsp`和`(b) main.jsp`，如下所示 -

**以下是`date.jsp`文件的内容-**

```
<p>Today's date: <%= (new java.util.Date()).toLocaleString()%></p>
```

**以下是`main.jsp`文件的内容-**

```
<html>
   <head>
      <title>The include Action Example</title>
   </head>

   <body>
      <center>
         <h2>The include action Example</h2>
         <jsp:forward page = "date.jsp" />
      </center>
   </body>
</html>
```

现在让我们将所有这些文件保留在根目录中并尝试访问`main.jsp`。这将显示如下结果。

这里它丢弃了主页中的内容，仅显示转发页面中的内容。

```
   Today's date: 12-Sep-2010 14:54:22
```

## `<jsp:plugin>` 操作

`plugin`操作用于将 Java 组件插入到 JSP 页面中。它确定浏览器的类型并根据需要插入`<object>`或`<embed>`标记。

如果所需的插件不存在，则会下载该插件，然后执行 Java 组件。Java 组件可以是`Applet`或`JavaBean`。

插件操作有几个与用于格式化 Java 组件的常见 HTML 标记相对应的属性。`<param>`元素还可用于向`Applet`或 Bean 发送参数。

以下是使用插件操作的典型语法 -

```
<jsp:plugin type = "applet" codebase = "dirname" code = "MyApplet.class"
   width = "60" height = "80">
   <jsp:param name = "fontcolor" value = "red" />
   <jsp:param name = "background" value = "black" />

   <jsp:fallback>
      Unable to initialize Java Plugin
   </jsp:fallback>

</jsp:plugin>
```

如果您有兴趣，可以使用一些小程序尝试此操作。新元素`<fallback>`元素可用于指定在组件失败时发送给用户的错误字符串。

## `<jsp:element>`、`<jsp:attribute>`和`<jsp:body>`操作

`<jsp:element>`、`<jsp:attribute>`和`<jsp:body>`操作用于动态定义 XML 元素。动态这个词很重要，因为它意味着 XML 元素可以在请求时生成，而不是在编译时静态生成。

以下是动态定义 XML 元素的简单示例 -

```
<%@page language = "java" contentType = "text/html"%>
<html xmlns = "http://www.w3c.org/1999/xhtml"
   xmlns:jsp = "http://java.sun.com/JSP/Page">

   <head><title>Generate XML Element</title></head>

   <body>
      <jsp:element name = "xmlElement">
         <jsp:attribute name = "xmlElementAttr">
            Value for the attribute
         </jsp:attribute>

         <jsp:body>
            Body for XML element
         </jsp:body>

      </jsp:element>
   </body>
</html>
```

这将在运行时生成以下 HTML 代码 -

```
<html xmlns = "http://www.w3c.org/1999/xhtml" xmlns:jsp = "http://java.sun.com/JSP/Page">
   <head><title>Generate XML Element</title></head>

   <body>
      <xmlElement xmlElementAttr = "Value for the attribute">
         Body for XML element
      </xmlElement>
   </body>
</html>
```

## `<jsp:text>` 操作

`<jsp:text>`操作可用于在 JSP 页面和文档中写入模板文本。以下是此操作的简单语法 -

```
<jsp:text>Template data</jsp:text>
```

模板主体不能包含其他元素；它只能包含文本和 EL 表达式（注 - EL 表达式将在后续章节中解释）。请注意，在 XML 文件中，您不能使用`${whatever > 0}`等表达式，因为大于号是非法的。相反，请使用`gt`形式，例如`${whatever gt 0}`或替代方法是将值嵌入到`CDATA`部分中。

```
<jsp:text><![CDATA[<br>]]></jsp:text>
```

如果您需要包含`DOCTYPE`声明（例如`XHTML`），则还必须使用`<jsp:text>`元素，如下所示 -

```
<jsp:text><![CDATA[<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
   "DTD/xhtml1-strict.dtd">]]></jsp:text>

   <head><title>jsp:text action</title></head>

   <body>
      <books><book><jsp:text>  
         Welcome to JSP Programming
      </jsp:text></book></books>
   </body>
</html>
```

尝试使用和不使用`<jsp:text>`操作的上述示例。

# JSP - 隐式对象

在本章中，我们将讨论 JSP 中的隐式对象。这些对象是 JSP 容器在每个页面中提供给开发人员的 Java 对象，开发人员可以直接调用它们，而无需显式声明。JSP 隐式对象也称为`预定义变量`。

下表列出了 JSP 支持的九个隐式对象：

| 编号 | 对象及描述 |
| :--- | :--- |
| 1 | `request` - 这是与请求关联的`HttpServletRequest`对象。 |
| 2 | `response` - 这是与客户端响应关联的`HttpServletResponse`对象。 |
| 3 | `out` - 这是用于将输出发送到客户端的`PrintWriter`对象。 |
| 4 | `session` - 这是与请求关联的`HttpSession`对象。 |
| 5 | `application` - 这是与应用程序上下文关联的`ServletContext`对象。 |
| 6 | `config` - 这是与页面关联的`ServletConfig`对象。 |
| 7 | `pageContext` - 这封装了服务器特定功能的使用，例如更高性能的`JspWriter`。 |
| 8 | `page` - 这只是`this`的同义词，用于调用翻译后的 servlet 类定义的方法。 |
| 9 | `exception` - `Exception`对象允许指定的 JSP 访问异常数据。 |

## 请求对象

`request`对象是`javax.servlet.http.HttpServletRequest`对象的实例。每次客户端请求页面时，JSP 引擎都会创建一个新对象来表示该请求。

`request`对象提供了获取 HTTP 标头信息的方法，包括表单数据、cookie、HTTP 方法等。

我们可以在后续章节中介绍与请求对象相关的完整方法集 - [JSP - 客户端请求](/jsp/jsp_client_request.htm)。

## 响应对象

`response`对象是`javax.servlet.http.HttpServletResponse`对象的实例。正如服务器创建请求对象一样，它也创建一个对象来表示对客户端的响应。

`response`对象还定义了处理创建新 HTTP 标头的接口。通过这个对象，JSP 程序员可以添加新的 cookie 或日期戳、HTTP 状态代码等。

我们将在后续章节中介绍与响应对象相关的完整方法集 - [JSP - 服务器响应](/jsp/jsp_server_response.htm)。

## 输出对象

`out`隐式对象是`javax.servlet.jsp.JspWriter`对象的实例，用于发送响应中的内容。

根据页面是否缓冲，初始`JspWriter`对象的实例化方式有所不同。使用`page`指令的`buffered = 'false'`属性可以轻松关闭缓冲。

`JspWriter`对象包含与`java.io.PrintWriter`类大部分相同的方法。然而，`JspWriter`有一些额外的方法旨在处理缓冲。与`PrintWriter`对象不同，`JspWriter`抛出`IOExceptions`。

下表列出了我们将用来编写`boolean`、`char`、`int`、`double`、`object`、`String`等的重要方法。

| 编号 | 方法及说明 |
| :--- | :--- |
| 1 | `out.print(数据类型 dt)` - 打印数据类型值 |
| 2 | `out.println(数据类型 dt)` - 打印数据类型值，然后用换行符终止该行。 |
| 3 | `out.flush()` - 冲洗流。 |

## 会话对象

`session`对象是`javax.servlet.http.HttpSession`的实例，其行为与会话对象在 Java Servlet 下的行为完全相同。

`session`对象用于跟踪客户端请求之间的客户端会话。我们将在后续章节中介绍会话对象的完整用法 - [JSP - 会话跟踪](/jsp/jsp_session_tracking.htm)。

## 应用对象

`application`对象是生成的 Servlet 的`ServletContext`对象的直接包装器，实际上是`javax.servlet.ServletContext`对象的实例。

该对象是 JSP 页面整个生命周期的表示。该对象在 JSP 页面初始化时创建，并在通过`jspDestroy()`方法删除 JSP 页面时删除。

通过向`application`添加属性，您可以确保组成 Web 应用程序的所有 JSP 文件都可以访问它。

我们将在 [JSP - Hits Counter](/jsp/jsp_hits_counter.htm) 章节中检查`application`对象的使用。

## 配置对象

`config`对象是`javax.servlet.ServletConfig`的实例，并且是`ServletConfig`对象的直接包装器。