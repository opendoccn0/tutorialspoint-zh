# SpecFlow - Visual Studio 安装

* * *

在本章中，我们将看到Visual Studio的安装和项目配置的过程。

## 安装

导航到链接 - [https://www.visualstudio.com/en-us/downloads/download-visual-studio-vs.aspx](https://visualstudio.microsoft.com/downloads/download-visual-studio-vs.aspx)

对于 Visual Studio 的社区版本，请单击**“社区”**部分下的**“免费下载”**。

**![视觉工作室安装](img/686214697ea39cb0f1337a760b0ed9ae.png)

.exe 文件被下载到我们的系统中。双击它。

![Visual Studio 下载](img/362a0b1d087085a620890f660f23c297.png)

**出现**Visual Studio 安装程序弹出窗口。**单击**继续**。下载和安装过程开始。**

**![视觉工作室安装程序](img/92763f9c22441ff25873eb47081c97ea.png)

安装完成后，选择选项**.NET 桌面开发**。然后单击**“安装”**。

![桌面开发](img/1b3a31c4a8f2a4ef02c5067744e53a0a.png)

开始下载并安装软件包。

![桌面套餐](img/659d5dc31f5fa43d2f275096591d72ce.png)

完成后，单击**“重新启动”**。

![桌面重启](img/3a68d5642b48fd2a57300dff3649be0d.png)

从开始菜单中，键入 Visual Studio。

![桌面型](img/0582d348e181509de9dd36e99093aba9.png)

单击 Visual Studio，出现欢迎屏幕。

![桌面欢迎屏幕](img/4dfc382639e6f0d4d36f557d3be12eb6.png)

与此同时，**Visual Studio**弹出窗口也会出现。如果您没有现有的

帐户，单击**“现在不，可能稍后**”链接并继续。

![桌面弹出窗口](img/4887e820ea42eb0a025dae1eeb03cf8d.png)

选择主题颜色，然后单击**“启动 Visual Studio”**。

![桌面颜色](img/9965daf9fcb9535ef4acf68c3c3f39af.png)

## 项目配置

Visual Studio 登录页面打开后，单击**“创建新项目”**。

![桌面配置](img/4ba00e996df23a0a2c919f4ead10b346.png)

我们将创建一个新的 C# 类库。在搜索框中输入**类库核心。**选择选项“**类库 (.NET Core)”**，然后单击**“下一步”**。

![类库核心](img/7bad5593d7f29517c1ddd8896e094744.png)

提供项目名称和位置，然后单击**“创建”**。

![班级图书馆位置](img/0391c77f9f0a42f98aefcf6b86b9b1b6.png)

### 项目代码实现

```
using System;
namespace ClassLibrary2 {
   public class Class1 {
      public int Number1 { get; set; }
      public int Number2 { get; set; }
      public int Subtraction() {
         throw new NotImplementedException();
      }
   }
}

```

要构建此解决方案，请转到**“构建”**菜单，然后选择**“构建解决方案”**。

![构建解决方案](img/de089e60a9216b25dd1bf6f84da0a253.png)

显示构建成功消息，我们已在 Visual Studio 中成功创建了一个项目。****