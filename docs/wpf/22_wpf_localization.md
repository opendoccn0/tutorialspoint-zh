# WPF - 本地化

* * *

本地化是将应用程序资源转换为应用程序支持的特定文化的本地化版本。

当您开发应用程序并且您的应用程序仅以一种语言提供时，您就限制了客户数量和业务规模。如果您想增加客户群，从而增加您的业务，那么您的产品必须可供全球受众使用和接触。对您的产品进行经济高效的**本地化**是接触更多客户的最佳、最经济的方式之一。

**在 WPF 中，使用resx**文件可以非常轻松地创建可本地化的应用程序，这是最简单的本地化解决方案。让我们举一个简单的例子来理解它是如何工作的 -

*   创建一个名为**WPFLocalization**的新 WPF 项目。

*   在解决方案资源管理器中，您将在 Properties 文件夹下看到 Resources.resx 文件。

![本土化](img/d0c126e5e33dfe1aeab99b5077fd387a.png)

*   将访问修饰符从内部更改为公共，以便可以在 XAML 文件中访问它。

![WPF 本地化的变化](img/1932df6703f3e4c232d03a5f5a80f265.png)

*   现在添加我们将在应用程序中使用的以下字符串的名称和值。

![添加字符串名称](img/dd0d4dcc0d3463cae400989da076b290.png)

*   制作 Resources.resx 文件的两个副本，名称分别为 Resources.en.resx 和 Resources.ru-RU.resx。这些是特定于语言和国家/地区名称的命名约定，可以在国家语言支持 (NLS) API 参考 ( [https://msdn.microsoft.com/en-us/goglobal/bb896001.aspx](https://msdn.microsoft.com/en-us/goglobal/bb896001.aspx) ) 页面上找到。

*   将 Resources.ru-RU.resx 中的值更改为俄语单词，如下所示。

![更改资源中的值](img/67bcbea3ee56ccb406f8719e19d1745a.png)

*   让我们转到设计窗口并拖动三个文本框、三个标签和三个按钮。

*   在 XAML 文件中，首先添加命名空间声明以使用本地化资源*xmlns:p = "clr-namespace:WPFLocalization.Properties"*

*   设置所有控件的属性，如下所示。在此示例中，我们不会在 XAML 文件中对标签、按钮和窗口标题的内容使用硬编码字符串。我们将使用 *.resx 文件中定义的字符串。例如，对于窗口的标题，我们使用 *.resx 文件中定义的标题字符串，如下所示*“Title = "{x:Static p:Resources.Title}"”*

*   下面是 XAML 文件，在其中创建控件并使用不同的属性进行初始化。

```
<Window x:Class = "WPFLocalization.MainWindow" 
   xmlns = "http://schemas.microsoft.com/winfx/2006/xaml/presentation" 
   xmlns:x = "http://schemas.microsoft.com/winfx/2006/xaml" 
   xmlns:local = "clr-namespace:WPFLocalization" 
   xmlns:p = "clr-namespace:WPFLocalization.Properties"
   Title = "{x:Static p:Resources.Title}" Height = "350" Width = "604">

   <Grid> 
      <TextBox x:Name = "textBox" HorizontalAlignment = "Left" Height = "23" 
         Margin = "128,45,0,0" TextWrapping = "Wrap" VerticalAlignment = "Top" Width = "304"/>

      <Label x:Name = "label" Content = "{x:Static p:Resources.Name}"
         HorizontalAlignment = "Left" Margin = "52,45,0,0" VerticalAlignment = "Top" Width = "86"/>

      <TextBox x:Name = "textBox1" HorizontalAlignment = "Left" Height = "23" 
         Margin = "128,102,0,0" TextWrapping = "Wrap" VerticalAlignment = "Top" Width = "304"/> 

      <Label x:Name = "label1" Content = "{x:Static p:Resources.Address}" 
         HorizontalAlignment = "Left" Margin = "52,102,0,0" VerticalAlignment = "Top" Width = "86"/>

      <TextBox x:Name = "textBox2" HorizontalAlignment = "Left" Height = "23" 
         Margin = "128,157,0,0" TextWrapping = "Wrap" VerticalAlignment = "Top" Width = "80"/>

      <Label x:Name = "label2" Content = "{x:Static p:Resources.Age}" 
         HorizontalAlignment = "Left" Margin = "52,157,0,0" VerticalAlignment = "Top" Width = "86"/>

      <Button x:Name = "button" Content = "{x:Static p:Resources.OK_Button}" 
         HorizontalAlignment = "Left" Margin = "163,241,0,0" VerticalAlignment = "Top" Width = "75"/> 

      <Button x:Name = "button1" Content = "{x:Static p:Resources.Cancel_Button}" 
         HorizontalAlignment = "Left" Margin = "282,241,0,0" VerticalAlignment = "Top" Width = "75"/>

      <Button x:Name = "button2" Content = "{x:Static p:Resources.Help_Button}" 
         HorizontalAlignment = "Left" Margin = "392,241,0,0" VerticalAlignment = "Top" Width = "75"/> 
   </Grid> 

 </Window>

```

*   当上面的代码被编译并执行时，您将看到以下包含不同控件的窗口。

![本地化示例](img/a03d3504f00d6d10baf2996981d69fd8.png)

*   默认情况下，程序使用默认的Resources.resx。如果您想显示在​​ Resources.ru-RU.resx 文件中定义的俄语文本，那么您需要在程序启动时在 App.xaml 文件中显式设置区域性，如下所示。

```
using System.Windows;

namespace WPFLocalization {
   /// <summary> 
      /// Interaction logic for App.xaml 
   /// </summary> 

   public partial class App : Application {

      App() { 
         System.Threading.Thread.CurrentThread.CurrentUICulture = new System.Globalization.CultureInfo("ru-RU");
         //System.Threading.Thread.CurrentThread.CurrentUICulture = new System.Globalization.CultureInfo("en"); 
      } 
   } 
}

```

当您运行应用程序时，您将看到所有俄语文本。

![运行应用程序](img/732cf6b6b8a1c8908f6b91fbe276a951.png)

我们建议您执行上述代码并为其他区域性创建 resx 文件。