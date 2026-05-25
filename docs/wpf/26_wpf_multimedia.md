# WPF-多媒体

* * *

**WPF 应用程序使用MediaElement**支持视频和音频。它允许您将音频和视频集成到应用程序中。MediaElement 类的工作方式与 Image 类类似。您只需将其指向媒体，它就会呈现它。主要区别在于，它将是一个移动图像，但如果您将其指向仅包含音频而不包含视频的文件（例如 MP3），它将播放该文件，而不会在屏幕上显示任何内容。

WPF 支持所有类型的视频/音频格式，具体取决于计算机配置。如果媒体文件可以在媒体播放器中播放，那么它也可以在同一台计算机上的 WPF 中运行。

## 例子

让我们举一个例子来了解如何将多媒体集成到您的应用程序中。

*   创建一个名为**WPFMultimedia**的新 WPF 项目。

*   以下 XAML 代码创建一个媒体元素和三个按钮，并使用一些属性对它们进行初始化。

```
<Window x:Class = "WPFMultimedia.MainWindow" 
   xmlns = "http://schemas.microsoft.com/winfx/2006/xaml/presentation"
   xmlns:x = "http://schemas.microsoft.com/winfx/2006/xaml" 
   xmlns:d = "http://schemas.microsoft.com/expression/blend/2008" 
   xmlns:mc = "http://schemas.openxmlformats.org/markup-compatibility/2006" 
   xmlns:local = "clr-namespace:WPFMultimedia" 
   mc:Ignorable = "d" Title = "MainWindow" Height = "350" Width = "604"> 

   <Grid> 
      <StackPanel HorizontalAlignment = "Center" VerticalAlignment = "Center"> 
         <MediaElement Name = "myMedia" Source = "D:\MicrosoftMVA.mp4" 
            LoadedBehavior = "Manual" Width = "591" Height = "274" /> 
         <StackPanel Orientation = "Horizontal" Margin = "0,10,0,0">
            <Button Content = "Play" Margin = "0,0,10,0" Padding = "5" Click = "mediaPlay" /> 
            <Button Content = "Pause" Margin = "0,0,10,0" Padding = "5" Click = "mediaPause" />
            <Button x:Name = "muteButt" Content = "Mute" Padding = "5" Click = "mediaMute" /> 
         </StackPanel> 
      </StackPanel>
   </Grid> 

</Window>

```

以下是不同按钮的 Click 事件在 C# 中的实现。

```
using System; 
using System.Windows; 

namespace WPFMultimedia { 

   public partial class MainWindow : Window { 

      public MainWindow() { 
         InitializeComponent(); 
         myMedia.Volume = 100; 
         myMedia.Play(); 
      } 

      void mediaPlay(Object sender, EventArgs e) { 
         myMedia.Play(); 
      }  

      void mediaPause(Object sender, EventArgs e) { 
         myMedia.Pause();
      } 

      void mediaMute(Object sender, EventArgs e) { 

         if (myMedia.Volume == 100) { 
            myMedia.Volume = 0; 
            muteButt.Content = "Listen"; 
         } 
         else { 
            myMedia.Volume = 100; 
            muteButt.Content = "Mute"; 
         } 
      } 
   } 
}

```

当您编译并执行上述代码时，将产生以下窗口。您可以使用三个按钮播放视频并控制其播放。

![多媒体](img/41c3a782d0eb01d5027f2786436ccec5.png)

使用按钮可以暂停、静音和播放视频。

## 语音合成器

WPF 具有将文本转换为语音的功能。此 API 包含在 System.Speech 命名空间中。**SpeechSynthesizer**类将文本转换为口语单词。

### 例子

让我们看一个简单的例子。

*   创建一个名为**WPFTextToSpeech**的新 WPF 项目。

*   我们需要添加 System.Speech 程序集作为**SpeechSynthesizer**类工作的参考。

*   右键单击“引用”并选择“添加引用”。

![WPF 文本转语音](img/e60d4f90095b605d1a7d2cf071c1223b.png)

*   将打开参考管理器对话框。现在选中 System.Speech 复选框

![参考管理器对话框](img/f86d1ceb7160e1e89047c90d7756e1a9.png)

*   单击“确定”按钮。您可以在参考文献中看到 System.Speech 程序集。

![系统语音](img/0b23447d153b0c7b0b890f428f0e73df.png)

*   现在将一个按钮和一个文本框从工具箱拖到设计窗口中。

*   以下 XAML 代码创建一个按钮和一个文本框，并使用一些属性对它们进行初始化。

```
<Window x:Class = "WPFTextToSpeech.MainWindow" 
   xmlns = "http://schemas.microsoft.com/winfx/2006/xaml/presentation" 
   xmlns:x = "http://schemas.microsoft.com/winfx/2006/xaml" 
   xmlns:d = "http://schemas.microsoft.com/expression/blend/2008" 
   xmlns:mc = "http://schemas.openxmlformats.org/markup-compatibility/2006" 
   xmlns:local = "clr-namespace:WPFTextToSpeech"
   mc:Ignorable = "d" Title = "MainWindow" Height = "350" Width = "604"> 

   <Grid> 
      <Button x:Name = "button" Content = "Speak"  
         HorizontalAlignment = "Left" Margin = "218,176,0,0"  
         VerticalAlignment = "Top" Width = "75"/> 

      <TextBox x:Name = "textBox" HorizontalAlignment = "Left"  
         Height = "23" Margin = "60,104,0,0" TextWrapping = "Wrap"  
         VerticalAlignment = "Top" Width = "418"/> 
   </Grid> 

</Window> 

```

*   这是 C# 中的简单实现，它将文本框中的文本转换为口语单词。

```
using System.Speech.Synthesis; 
using System.Windows; 

namespace WPFTextToSpeech { 
   /// <summary> 
      /// Interaction logic for MainWindow.xaml 
   /// </summary> 

   public partial class MainWindow : Window { 

      public MainWindow() { 
         InitializeComponent(); 
      } 

      private void button_Click(object sender, RoutedEventArgs e) { 

         if (textBox.Text != "") {
            SpeechSynthesizer speechSynthesizer = new SpeechSynthesizer(); 
            speechSynthesizer.Speak(textBox.Text);  
         } 
         else { 
            MessageBox.Show("Write some thing in the textbox!");
         } 
      } 
   }
} 

```

当您编译并执行上述代码时，将产生以下窗口。现在，在文本框中输入 Hello World，然后单击“讲话”按钮。

![多媒体输出1](img/e2d5290371e96154a77a36d18d7d6dfa.png)

它将发出“Hello World”的声音。如果您未在文本框中输入任何内容，则会闪烁以下消息。

![多媒体输出2](img/38ef75ab451632fea8f6c97dd71602d4.png)

我们建议您执行上面的示例。