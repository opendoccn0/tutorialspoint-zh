# Selenium - 远程控制

* * *

## 什么是Selenium RC？

Selenium Remote Control (RC) 是 Selenium WebDriver（Selenium 2.0）出现之前持续了很长时间的主要 Selenium 项目。现在Selenium RC已经很少使用了，因为WebDriver提供了更强大的功能，但是用户仍然可以继续使用RC来开发脚本。

它允许我们借助 Java、C#、Perl、Python 和 PHP 等编程语言的全部功能来编写自动化 Web 应用程序 UI 测试，以创建更复杂的测试，例如读写文件、查询数据库以及通过电子邮件发送测试结果。

## Selenium RC 架构

Selenium RC 的工作方式是客户端库可以与 Selenium RC 服务器进行通信，传递每个 Selenium 命令来执行。然后服务器使用 Selenium-Core JavaScript 命令将 Selenium 命令传递到浏览器。

浏览器使用其 JavaScript 解释器执行 Selenium 命令。

![SeleniumIDE 52](img/1d87254862536ab91dbdde2f9891f8f4.png)

Selenium RC 分为两部分。

*   Selenium 服务器启动并终止浏览器。除此之外，它还解释并执行 Selenese 命令。它还通过拦截和验证浏览器与被测应用程序之间传递的 HTTP 消息来充当 HTTP 代理。

*   客户端库提供每种编程语言（Java、C#、Perl、Python 和 PHP）与 Selenium-RC 服务器之间的接口。

## RC 脚本

现在让我们使用 Selenium Remote Control 编写一个示例脚本。让我们使用[http://www.calculator.net/](http://www.seleniumhq.org/download/)来了解 Selenium RC。我们将使用“数学计算器”模块下的“百分比计算器”执行百分比计算。

**步骤 1** - 启动 Selenium Remote Control（在命令提示符的帮助下）。

**步骤 2** - 启动 Selenium RC 后，打开 Eclipse 并创建一个“新项目”，如下所示。

![SeleniumIDE 53](img/d3c3a48a62803fa17a59fcd0f2826109.png)

**步骤 3** - 输入项目名称并单击“下一步”按钮。

![SeleniumIDE 54](img/4b219a7475c64ce3a0d0ab4900a85774.png)

**步骤 4** - 验证源、项目、库和输出文件夹，然后单击“完成”。

![SeleniumIDE 55](img/4153fc1209d130aa5941481a510a16ee.png)

**步骤 5** - 右键单击​​“项目”容器并选择“配置构建路径”。

![SeleniumIDE 56](img/3fdd269b26f7ec15d4d61579d46d1e08.png)

**步骤 6** - 打开“selrcdemo”属性。导航到“库”选项卡并选择“添加外部 JAR”。选择我们下载的 Selenium RC jar 文件，它将如下所示。

![SeleniumIDE 57](img/70f8d50956ccfe0e632dcee058fc754b.png)

**步骤 7** - 引用的库如下所示。

![SeleniumIDE 58](img/0dae688ed83f6709832f4d6b5c0b869d.png)

**步骤 8** - 通过右键单击“src”文件夹并选择“新建”>>“类”来创建新的类文件。

![SeleniumIDE 59](img/eb652c34a30b53193ccee4f6139b553a.png)

**步骤 9** - 输入类文件的名称并启用“public static void main”，如下所示。

![SeleniumIDE 60](img/e15a4fcf7ea6e8d1a3e755f859d2d38f.png)

**步骤 10** - 在文件夹结构下创建创建的类，如下所示。

![SeleniumIDE 70](img/903cb74902dde7c92137b709b28ab6a1.png)

**步骤 11** - 现在是编码的时候了。以下代码中嵌入了注释，以便读者理解所提出的内容。

```
package selrcdemo;

import com.thoughtworks.selenium.DefaultSelenium;
import com.thoughtworks.selenium.Selenium;

public class rcdemo {
   public static void main(String[] args) throws InterruptedException {

      // Instatiate the RC Server
      Selenium selenium = new DefaultSelenium("localhost", 4444 , "firefox", "http://www.calculator.net");
      selenium.start();   // Start
      selenium.open("/");  // Open the URL
      selenium.windowMaximize();

      // Click on Link Math Calculator
      selenium.click("xpath = .//*[@id = 'menu']/div[3]/a");
      Thread.sleep(2500); // Wait for page load

      // Click on Link Percent Calculator
      selenium.click("xpath = .//*[@id = 'menu']/div[4]/div[3]/a");
      Thread.sleep(4000); // Wait for page load

      // Focus on text Box
      selenium.focus("name = cpar1");

      // enter a value in Text box 1
      selenium.type("css=input[name = \"cpar1\"]", "10");

      // enter a value in Text box 2
      selenium.focus("name = cpar2");
      selenium.type("css = input[name = \"cpar2\"]", "50");

      // Click Calculate button
      selenium.click("xpath = .//*[@id = 'content']/table/tbody/tr/td[2]/input");

      // verify if the result is 5
      String result = selenium.getText(".//*[@id = 'content']/p[2]");

      if (result == "5") {
         System.out.println("Pass");
      } else {
         System.out.println("Fail");
      }
   }
}

```

**步骤 12** - 现在，让我们通过单击“运行”按钮来执行脚本。

![SeleniumIDE 72](img/dfa5455a66a6927156deb4478c685293.png)

**步骤 13** - 脚本将开始执行，用户将能够在“命令历史记录”选项卡下查看命令历史记录。

![SeleniumIDE 71](img/c1e8b48d050f8f87fc4ebef9c6772f47.png)

**步骤 14** - 应用程序的最终状态如下所示。计算百分比并将结果显示在屏幕上，如下所示。

![SeleniumIDE 73](img/8a0891f9a716108b5ca64755d0a494d0.png)

**步骤 15** - 测试的输出打印在 Eclipse 控制台上，如下所示，因为我们已将输出打印到控制台。输出实时写入 HTML 文件或简单的文本文件中。

![SeleniumIDE 74](img/6d18dad1e434cb179b17d87f4590d6c7.png)