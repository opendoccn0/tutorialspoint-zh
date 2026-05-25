# Silverlight - 浏览器外应用程序

* * *

我们现在将探讨 Silverlight 对可安装在最终用户计算机上的应用程序的支持，以便像普通 Windows 应用程序一样在 Web 浏览器之外运行。您可能希望您的应用程序能够在浏览器外运行的三个主要原因 -

*   相互作用
*   离线
*   提升信任度

## 相互作用

它可以实现更好的交互设计。Web 的导航模型不太适合某些应用程序。例如，地址栏和后退按钮可能会浪费空间，而且毫无用处。

Silverlight 的重要性如下 -

*   Web 应用程序可以使用客户端技术（例如 Silverlight、Flash 或 AJAX）来为单个页面提供持续更新，从而可能消除导航到其他页面的需要。

*   在某些应用程序中，用户可能会在浏览器认为的单个页面上花费几分钟甚至几个小时。

*   对于此类应用程序，**“后退”**按钮最终可能会产生相当令人惊讶的退出应用程序的效果，因为它会将您转回到进入应用程序之前所在的任何页面。

*   显然，非类 Web 应用程序通常最好通过运行浏览器来提供服务，因为这样就摆脱了 Chrome 浏览器。一般来说，可用性并不是浏览器耗尽的唯一原因。

## 离线

使用此功能的另一个原因是启用离线执行。当安装 Silverlight 应用程序以进行浏览器外操作时，它会被复制到本地计算机上的每个用户存储库，并可通过启动应用程序的常用操作系统机制（例如 Windows 上的“开始”菜单）使用。

*   即使用户没有互联网连接，该应用程序也将可用。

*   显然，这仅对不完全依赖服务器端信息的应用程序有帮助。

*   例如，如果没有网络连接，包裹递送服务的自动跟踪应用程序就没有多大用处。

*   对于某些应用程序来说，在偶尔出现连接故障时继续工作的能力非常有帮助。

## 提升信任度

Silverlight 的版本 4 添加了对受信任应用程序的支持。Silverlight 的安全沙箱通常会阻止某些特权操作，例如访问用户的文件。

但是，浏览器外应用程序可能会请求提升。如果用户同意该请求，应用程序就能够执行任何普通 Windows 应用程序能够执行的更多工作，例如使用 COM 自动化或自定义窗口边框。

在浏览器内运行的应用程序永远不受信任，因此如果您想使用这些功能，则必须编写浏览器外应用程序。

## 启用带外

我们如何编写浏览器外应用程序？这很容易。**我们必须更改 Silverlight 项目属性中的单个设置，它只是向AppManifest.xaml**添加合适的设置。

让我们看看它是如何工作的。

*   当您的清单表明支持浏览器外执行时，这不会产生初始效果。该应用程序将像往常一样在浏览器中运行。

*   但是，如果用户单击鼠标右键，标准 Silverlight**上下文菜单**会提供一个额外的项目来在计算机上安装应用程序。

![上下文菜单](img/9ca738dd4e8a47135ce2a2d37eba9a37.png)

*   如果用户选择该项目，则会出现一个对话框，要求确认。它还询问是否可以从“开始”菜单、桌面或两者访问该应用程序。

![开始菜单](img/2b54ce471fcebd2951e25dc1822214f3.png)

*   您不必依赖上下文菜单。您还可以提供一个按钮，用户可以单击该按钮来安装应用程序，因为有一个 API，您可以调用来启动安装。

*   当您以编程方式启动安装时，用户仍然会看到该对话框。未经用户同意，您无法安装您的应用程序。

### Silverlight 应用程序

这是一个非常简单的 Silverlight 应用程序。下面给出的是它的 XAML 代码。

```
<UserControl x:Class = "SimpleOob.MainPage" 
   xmlns = "http://schemas.microsoft.com/winfx/2006/xaml/presentation" 
   xmlns:x = "http://schemas.microsoft.com/winfx/2006/xaml" 
   xmlns:d = "http://schemas.microsoft.com/expression/blend/2008" 
   xmlns:mc = "http://schemas.openxmlformats.org/markup-compatibility/2006" 
   mc:Ignorable = "d" 
   d:DesignHeight = "300" d:DesignWidth = "400">

   <Grid x:Name = "LayoutRoot" Background = "White"> 

      <Border BorderBrush = "Blue" BorderThickness = "4" CornerRadius = "20" >

         <Border.Background>

            <LinearGradientBrush StartPoint = "0,0" EndPoint = "0,1"> 
               <GradientStop Offset = "0.0" Color = "White" /> 
               <GradientStop Offset = "0.15" Color = "#cef" /> 
               <GradientStop Offset = "1.0" Color = "White" /> 
            </LinearGradientBrush> 

         </Border.Background> 

         <TextBlock HorizontalAlignment = "Center" VerticalAlignment = "Center" 
            Text = "Silverlight Application" TextOptions.TextHintingMode = "Animated" 
            TextAlignment = "Center" TextWrapping = "Wrap" 
            FontSize = "72" FontFamily = "Trebuchet MS" > 

               <TextBlock.Effect> 
                  <DropShadowEffect Color = "#888" /> 
               </TextBlock.Effect> 

         </TextBlock>

      </Border> 

   </Grid>

</UserControl>

```

**步骤 1** - 要启用浏览器外执行，请转到项目的**Properties**，然后单击 Silverlight 选项卡。我们需要做的就是 - 选中启用**浏览器外运行的应用程序**复选框。

![启用正在运行的应用程序](img/f6306801a1cc035d97dce81b4f10221a.png)

如果您运行此应用程序，您会发现您根本不会获得网络浏览器。

![简单的 Silverlight 应用程序](img/b7f28a4b428b9ec253defe71adfd0ef3.png)

事实上，Visual Studio 已经代表您做出了决定。当您启用**浏览器外**执行时，它会不公平地更改您的调试设置。

**步骤 2** - 因此，在**解决方案资源管理器**中，请注意 Silverlight 项目现在以粗体显示，表明它是一个启动项目。

![解决方案资源管理器应用程序](img/6dde8a200e24dc917f369f4a5bf48af6.png)

以前的情况并非如此。这是网络项目。现在，我们不希望这样，因为我们想展示该复选框如何为最终用户改变事情。

**步骤 3** - 我们将把 Web 项目设置回启动项目。

![启动项目](img/30f044d445c2b3d8f10a2d2f5eea4097.png)

**步骤 4** - 再次运行应用程序，您将看到应用程序现在回到浏览器中。

![运行应用程序项目](img/f75857001213bebfdbbcb09e69702bd7.png)

**步骤 5** - 右键单击​​网页。您将注意到上下文菜单中常见的 Silverlight 条目以及需要安装的额外项目。

![Silverlight 简单 OOB 应用程序](img/5ca1f7b17349969f9f0e48ac8e140143.png)

**步骤 6** - 当您选择第二个选项时，将出现安装应用程序对话框，如下所示。

![开始菜单](img/2b54ce471fcebd2951e25dc1822214f3.png)

请注意，它显示了应用程序来自的网站的根 URL。我们正在使用 Visual Studio 提供的本地调试 Web 服务器，这就是为什么它说 localhost。

**步骤 7** - 单击**“确定”**，应用程序将在独立于浏览器的自己的窗口中运行。

![简单的 Silverlight 应用程序](img/b7f28a4b428b9ec253defe71adfd0ef3.png)

人们可能很自然地认为该窗口以某种方式归浏览器所有或连接到浏览器，但事实并非如此。您可以关闭浏览器，该窗口仍然存在。更重要的是，您可以关闭此窗口，然后重新运行应用程序，而无需使用浏览器。

**步骤 8** - 如果您在**“开始”菜单中打开****“搜索”**对话框并开始键入应用程序名称，它将像任何普通 Windows 应用程序一样显示。

**![搜索对话框](img/a0a79acde32349f5ee5e6ea1082c8f1f.png)

**步骤 9** - 您可以在浏览器不在视线范围内的情况下运行它。

![简单的 Silverlight 应用程序](img/b7f28a4b428b9ec253defe71adfd0ef3.png)

### 卸载应用程序

应用程序上的默认上下文菜单提供了一种简单的方法来执行此操作。用户可以合理地期望以与卸载任何其他应用程序相同的方式卸载此应用程序。

![卸载应用程序](img/4b249e99a7a19cd274b722ee79e561f0.png)

您还可以通过右键单击网页并选择**“删除此应用程序...”来**删除。

![删除应用程序](img/58b1c4d0398214a7f3ae45ecdd6e8a71.png)

## 带外设置

尽管我们只需更改一个设置即可启用浏览器外操作，但实际上，您通常需要做的事情不止于此。AppManifest.xaml文件可以包含与**浏览器外**操作相关的多个设置，我们通常通过 Visual Studio 配置这些设置**。**

 **您可能已经注意到，当您选中复选框以启用**浏览器外运行**时，Visual Studio 会启用一个标记**为浏览器外**设置的按钮。

![浏览器外设置](img/2618b529e2c3a6c08f02694686f051e2.png)

让我们点击按钮看一下。它将产生以下对话框。

![简单的浏览器外应用程序](img/4d866b5253a18f62e10cedff90d87053.png)

*   **我们可以配置的第一件事是显示为Window Title 的**文本。

*   我们还可以选择修复窗口尺寸和位置，但我们暂时将其保留为自动。

*   安装后，此快捷方式名称将显示在**“开始”菜单和应用程序的桌面链接中。**

*   它也是出现在上下文菜单和安装应用程序对话框中的文本。

*   当我将鼠标悬停在快捷方式上时，此应用程序描述会出现在工具提示中。

*   我们可以提供各种尺寸的图标。这些必须内置到您的项目中。****