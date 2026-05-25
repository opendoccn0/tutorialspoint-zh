# SpecFlow - 配置 Selenium Webdriver

* * *

要在 Visual Studio 中配置 Selenium Webdriver，我们将借助**NUnit 框架**。该框架允许在 C# 中运行 Selenium 测试。

## 配置 NUnit 框架

我们首先创建一个 NUnit 项目。

Visual Studio 登录页面打开后，单击**“创建新项目”**。

![单位](img/6e4e7fada4c58b1934dfa0bc1b5dace8.png)

**在“创建新项目”**弹出窗口中出现的搜索框中键入**NUnit 。**从搜索结果中选择**NUnit测试项目(.NET Core) 。**单击**“下一步”**。

******![NUnit项目](img/e72169c570a64f5cef46dc94e30c8aa0.png)

输入项目名称和位置。然后单击**“创建”**继续。

![NUnit 项目名称](img/fbf540c45f9621ba0361b6a53355dd56.png)

由于项目是在NUnit（.Net Core）上建立的，因此应默认定义**Setup**和**Test方法。****此外，使用 NUnit.Framework 的**语句应反映在顶部。这将证明NUnit框架已成功配置。

![NUnit测试](img/bdc9bff9313dfba8fd265876d3759998.png)

## 配置 Selenium WebDriver

设置 NUnit 框架后，导航到“工具”菜单，选择“ **NuGet Package Manager”**，然后单击**“Package Manager Console”**。

![Selenium](img/9e810b4748bbd47f3e74bfc2bc5d21e7.png)

我们必须执行安装**Selenium Webdriver和 NUnit 所需的****包管理器**命令。

 **对于 Selenium 安装，请在包管理器控制台中运行以下命令 -

```
Install-Package Selenium.WebDriver
Install-Package Selenium.Firefox.WebDriver

```

对于 NUnit 安装，请在程序包管理器控制台中运行以下命令 -

```
Install-Package NUnit
Install-Package UUnit3TestAdapter

```

要检查安装状态，请在包管理器控制台中运行命令 -

```
Get-Package

```

![Selenium包](img/83954728bfd19d48bf5e650ad4ea093c.png)

### 在 C# 中使用 Selenium WebDriver 实现

```
using NUnit.Framework;
using OpenQA.Selenium;
using OpenQA.Selenium.Firefox;
using System;
namespace NUnitTestProject1{
   public class Tests{
      String u = "https://www.tutorialspoint.com/index.htm";
      IWebDriver d;
      [SetUp]
      public void Setup(){
         //creating object of FirefoxDriver
         d = new FirefoxDriver();        
      }
      [Test]
      public void Test1(){
         //launching URL
         d.Navigate().GoToUrl(u);
         Console.WriteLine("Url launched");
      }
      [TearDown]
      public void close_Browser(){
         d.Quit();
      }
   }
}

```

### 执行与输出

**从Test->Test Explorer**运行上述代码。测试资源管理器中的输出是 -

![Selenium测试](img/969981687ecda3cbd9bec0fc87c90a0b.png)

单击**打开此结果的附加输出链接**，我们应该获得**测试结果**和**标准输出**。

![测试结果](img/952427942238eaa28defa6d15de4da06.png)

**启动的 Url**是通过代码中的**Console.WriteLine**方法实现的输出获取的。********