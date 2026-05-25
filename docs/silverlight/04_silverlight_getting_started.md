# Silverlight - 入门

* * *

在本章中，我们将看一个 Silverlight 的工作示例。我们需要两件事 -

*   首先，我们需要一个网页。Silverlight 旨在用于丰富的互联网应用程序，它被设计为作为网页的一部分在网络浏览器内运行。该页面需要包含合适的标签来加载 Silverlight 插件。它还可以包括检测是否安装了 Silverlight 的逻辑，并且可以在不存在时提供一些后备用户界面。

*   我们需要的第二件事是 Silverlight 内容本身。本教程将重点介绍 Silverlight 的 .NET 编程模型。我们将创建一个已编译的 Silverlight 应用程序，其中包含 XAML（我们用来定义 Silverlight 用户界面的模型语言）和用 C# 编写的 .NET 代码的混合体。

## 创建网页

开始使用 Silverlight 的最简单方法是创建一个包含 HTML 页面且没有服务器端代码的普通网站。让我们看一个非常简单的例子。

**步骤 1** - 打开**Visual Studio** . 单击**“文件”**菜单，指向**“新建”**，然后单击**“项目”**。

![创建网页](img/925b7d4d59764db36c6767c82b16610c.png)

**步骤 2** -将打开**“新建项目”**对话框。在**“模板”**下，选择**“Visual C#”**，然后**单击“Silverlight”**。在右侧窗格中，选择 Silverlight 应用程序。

![选择 Silverlight 应用程序](img/5ced4969c18f1751615a0ae2cbdf8aa3.png)

输入项目名称和硬盘上的位置以保存项目，然后单击**“确定”**创建项目。

Silverlight 项目本身只是构建 Silverlight 内容，而该内容只是构成整个 Web 应用程序的众多资产中的一项。

单击**“确定”**。

**步骤 3** - 选中**托管 Silverlight 应用程序复选框**。默认是 ASP.NET Web 应用程序项目。

![新的 Silverlight 应用程序](img/a8d1660d77607973c70930f0b1291094.png)

**步骤 4** - MS-Visual Studio 创建了两个项目：Silverlight 项目和 ASP.NET Web 应用程序。现在，我们确实需要一个 ASP.NET Web 应用程序。**您可以在“解决方案资源管理器”**窗口中看到这一点，如下所示。

![解决方案浏览器](img/ab03c96d4b0c43507d1cc380622aa5a0.png)

任何可以通过 HTTP 提供内容的东西都可以，但这是**Visual Studio**，它理解 ASP.NET Web 技术，所以这就是它为我们提供的。

为了证明 Silverlight 不依赖于任何特定的服务器端技术，让我们删除这个**.aspx**文件，只留下纯静态 HTML 文件。

**步骤 5** - 右键单击​​ FirstExampleTestpage.aspx。从选项列表中，单击**“删除”**。

![FirstExampleTestpage.aspx](img/7b92e142fe40c570b9a0ebc8fba70667.png)

**步骤 6** - 将**FirstExampleTestPage.html**设置为**起始页**。

![FirstExampleTestpage.html](img/3f0cc7547a253a7c9280b638fc13db68.png)

MainPage.xaml文件定义 Silverlight 内容**的**用户界面。您可以直接编写 XAML 代码，也可以使用**Toolbox**拖放不同的 UI 元素。

**步骤 7 - 下面给出了****MainPage.xaml**中的简单代码，其中在**StackPanel**内定义了**Button**和**TextBlock**。

 **```
<UserControl x:Class = "FirstExample.MainPage" 
   xmlns = "http://schemas.microsoft.com/winfx/2006/xaml/presentation" 
   xmlns:x = "http://schemas.microsoft.com/winfx/2006/xaml" 
   xmlns:d = "http://schemas.microsoft.com/expression/blend/2008" 
   xmlns:mc = "http://schemas.openxmlformats.org/markup-compatibility/2006" 
   mc:Ignorable = "d" 
   d:DesignHeight = "300" d:DesignWidth = "400">  

   <Grid x:Name = "LayoutRoot" Background = "White"> 
      <StackPanel> 

         <TextBlock x:Name = "TextMessage"  
            Text = "Hello World!"  
            Margin = "5">
         </TextBlock> 

         <Button x:Name = "ClickMe"  
            Click = "ClickMe_Click"  
            Content = "Click Me!"  
            Margin = "5"> 
         </Button> 

      </StackPanel> 
   </Grid> 

</UserControl>

```

**步骤 8** - 此示例假设您已经创建了一个名为**ClickMe_Click**的事件处理方法。**这是MainPage.xaml.cs**文件中的内容。

```
using System.Windows; 
using System.Windows.Controls;

namespace FirstExample { 

   public partial class MainPage : UserControl { 

      public MainPage() { 
         InitializeComponent(); 
      } 

      private void ClickMe_Click(object sender, RoutedEventArgs e) { 
         TextMessage.Text = "Congratulations! you have created your first Silverlight Applicatoin"; 
      } 
   } 
}

```

**步骤 9** - Silverlight 应用程序可以在任何已安装的浏览器上运行。

![Silverlight应用程序运行](img/62e7ab61e948c7e05a0a16d1c35cb097.png)

**步骤 10** - 编译并执行上述代码后，您将看到以下网页。

![编译执行](img/8ab9f1ace1a94cfafefac21e3c1d98aa.png)

**步骤 11** - 现在，当您单击**Click Me按钮时，它将更新****TextBlock**中的文本，如下所示。

![文字更新](img/1f1c391a92480cefa7306a5735223a89.png)

我们建议您通过添加更多 UI 元素来执行上述示例。**