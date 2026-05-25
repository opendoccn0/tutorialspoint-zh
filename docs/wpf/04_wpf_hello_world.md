# WPF - 你好世界

* * *

在本章中，我们将开发一个简单的 Hello World WPF 应用程序。因此，让我们按照下面给出的步骤开始简单的实现。

*   单击“文件”>“新建”>“项目”菜单选项。

![项目菜单选项](img/00cf9356f5acc3a7f6bf374209c1357d.png)

*   将显示以下对话框。

![新建项目对话框](img/03127f0e50214f15bbcef1dfe6b3d4df.png)

*   在“模板”下，选择“Visual C#”，然后在中间面板中选择“WPF 应用程序”。

*   为项目命名。在名称字段中输入**HelloWorld**，然后单击“确定”按钮。

*   默认情况下会创建两个文件，一个是**XAML**文件（mainwindow.xaml），另一个是**CS**文件（mainwindow.cs）

*   在 mainwindow.xaml 上，您将看到两个子窗口，一个是**设计窗口**，另一个是**源**（XAML）**窗口**。

*   在 WPF 应用程序中，有两种方法可以为应用程序设计 UI。一种方法是简单地将 UI 元素从工具箱拖放到设计窗口。第二种方法是通过为 UI 元素编写 XAML 标记来设计 UI。当使用拖放功能进行 UI 设计时，Visual Studio 会处理 XAML 标记。

*   在 mainwindow.xaml 文件中，默认写入以下 XAML 标记。

```
<Window x:Class = "HelloWorld.MainWindow" 
   xmlns = "http://schemas.microsoft.com/winfx/2006/xaml/presentation" 
   xmlns:x = "http://schemas.microsoft.com/winfx/2006/xaml"
   Title = "MainWindow" Height = "350" Width = "604">

   <Grid> 
   </Grid> 

</Window> 

```

*   默认情况下，网格被设置为页面后的第一个元素。
*   让我们转到工具箱并将 TextBlock 拖到设计窗口中。

![工具箱](img/997f3661f7a9e8a49f433d7932c831e0.png)

*   您将在设计窗口中看到 TextBlock。

![文本块](img/ac2f7c47a7c2f538d05935883bf684f7.png)

*   当您查看源窗口时，您将看到 Visual Studio 已为您生成了 TextBlock 的 XAML 代码。

*   让我们将 XAML 代码中 TextBlock 的 Text 属性从 TextBlock 更改为 Hello World。

```
<Window x:Class = "HelloWorld.MainWindow" 
   xmlns = "http://schemas.microsoft.com/winfx/2006/xaml/presentation" 
   xmlns:x = "http://schemas.microsoft.com/winfx/2006/xaml"
   Title = "MainWindow" Height = "350" Width = "604"> 

   <Grid> 
      <TextBlock x:Name = "textBlock" HorizontalAlignment = "Left"
         Margin = "235,143,0,0" TextWrapping = "Wrap" Text = "Hello World!"
         VerticalAlignment = "Top" Height = "44" Width = "102" /> 
   </Grid> 

</Window> 

```

*   现在，您还将在设计窗口上看到更改。

![设计窗口](img/55d6ec5f7666f0662f57c065dcd90417.png)

编译并执行上述代码后，您将看到以下窗口。

![第一个 WPF 应用程序](img/24fb38af84fc992556cc928c53854cf1.png)

恭喜！您已经设计并创建了您的第一个 WPF 应用程序。