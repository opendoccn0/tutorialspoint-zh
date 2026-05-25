# 受约束与无约束布局

* * *

Silverlight 中的布局始终以两种模式之一发生：受约束或无约束。约束布局是其中一种容器强加宽度或高度的布局。例如，通常使用 CSS 的 Web 浏览器始终决定 Silverlight 插件的整体尺寸。

一些重要的功能是 -

*   顶级元素布局在水平和垂直方向上均受到限制。无论它生成什么布局，它最终都必须始终得到浏览器施加的大小的结果。

*   有些元素最终采用**无约束**布局，这意味着元素可以自由选择自己的大小。例如，垂直**StackPanel**内的元素在垂直方向上不受约束。

*   StackPanel 将为它们提供所需的高度。事实上，即使没有足够的空间，它也会这样做。它将告诉元素它们具有所需的高度，然后裁剪任何不适合的高度。

*   大多数 Silverlight 用户界面都包含这两种布局样式的混合。无论其父级是否施加约束，**StackPanel**始终会在堆叠方向上执行**无约束布局。****当高度或宽度设置为Auto**时，网格行或列也是如此。

假设您有一个元素，该元素位于施加固定水平宽度的容器内。默认情况下，您的元素将被拉伸以填充空间。如果将对齐方式设置为左对齐、右对齐或居中对齐，则会删除约束。

![受约束 无约束](img/7f5d33b540ca09840189cdea4e6a475d.png)

该元素将只采用它需要的宽度。当然，您可以引入固定宽度或高度的约束。

*   无约束布局有时称为**“内容大小”**，因为无约束元素的大小通常由其内容决定。

*   内容大小是 Silverlight 布局中的一个重要思想。它使布局能够适应所显示的任何信息。

| 先生。没有。 | 控制和说明 |
| 1 | [网格分割器](/silverlight/silverlight_gridsplitter.htm)约束可能来自包含的浏览器或设计中的固定尺寸。然而，有时让用户施加约束是有用的。 |
| 2 | [滚动查看器](/silverlight/silverlight_scrollviewer.htm)某些用户界面最终需要显示的信息多于可用空间所能容纳的信息。对此的一种常见解决方案是提供可滚动区域。Silverlight 通过 ScrollViewer 使这一切变得非常容易。 |
| 3 | [边界](/silverlight/silverlight_border.htm)布局用户界面时要记住的另一个有用元素是边框。 |

## 全屏模式

Silverlight插件能够接管整个屏幕。您可以在帮助程序类上设置一个属性以进入全屏模式。然而，出于安全目的，存在一些限制。防止网站随意占领屏幕并做出一些邪恶的事情，例如伪造询问用户密码的提示。

要进入全屏模式，您需要从应用程序对象获取 Host.Content 属性，并将其 IsFullScreen 属性设置为 true。

让我们看一个简单的例子，它切换属性，因此它会在全屏和正常之间来回翻转。

```
<UserControl x:Class = "FullScreenExample.MainPage" 
   xmlns = "http://schemas.microsoft.com/winfx/2006/xaml/presentation" 
   xmlns:x = "http://schemas.microsoft.com/winfx/2006/xaml" 
   xmlns:d = "http://schemas.microsoft.com/expression/blend/2008" 
   xmlns:mc = "http://schemas.openxmlformats.org/markup-compatibility/2006" 
   mc:Ignorable = "d" 
   d:DesignHeight = "300" d:DesignWidth = "400">

   <Border BorderBrush = "Gray" BorderThickness = "4" CornerRadius = "30" Padding = "20"> 

      <Border.Background> 
         <LinearGradientBrush StartPoint = "0,0" EndPoint = "0,1"> 
            <GradientStop Offset = "0" Color = "Wheat" /> 
            <GradientStop Offset = "1" Color = "BurlyWood" />
         </LinearGradientBrush> 
      </Border.Background> 

      <Grid x:Name = "LayoutRoot"> 
         <Button x:Name = "fullScreenButton" HorizontalAlignment = "Center" 
            VerticalAlignment = "Center" FontSize = "30" Width = "300" 
            Height = "100" Content = "Go Full Screen" Click = "Button_Click" /> 
      </Grid> 

   </Border> 

</UserControl> 

```

下面是一段 C# 代码，用于启动从全屏返回正常状态。**您可以通过处理Host.Content**对象**FullScreenChanged**事件来确定何时发生这种情况。

```
using System; 
using System.Windows; 
using System.Windows.Controls;  

namespace FullScreenExample { 

   public partial class MainPage : UserControl { 

      public MainPage() { 
         InitializeComponent();  
         App.Current.Host.Content.FullScreenChanged += Content_FullScreenChanged; 
      }

      void Content_FullScreenChanged(object sender, EventArgs e) { 

         if (Application.Current.Host.Content.IsFullScreen) { 
            fullScreenButton.Content = "Return to Normal"; 
         } else { 
            fullScreenButton.Content = "Go Full Screen";
         } 
      }

      private void Button_Click(object sender, RoutedEventArgs e) { 
         var content = Application.Current.Host.Content; 
         content.IsFullScreen = !content.IsFullScreen; 
      } 

   } 
}

```

当上面的代码被编译并执行时，您将看到以下输出。

![全屏模式](img/d3ca5b08f281e6c33a1d9b17ec626e40.png)

当用户单击**“全屏”**按钮时，它将切换到全屏模式。

![全屏按钮](img/9e933c5ac7a9f4816c4d4ce1b78b7f54.png)

请注意，按钮的文本已更改。现在显示**“恢复正常”**。如果再次单击它或按 Esc 键，它将退出全屏模式。