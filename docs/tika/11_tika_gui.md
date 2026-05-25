# 蒂卡-GUI

* * *

## 图形用户界面 (GUI)

*   Tika 在以下链接中提供了一个 jar 文件及其源代码：[https://tika.apache.org/download.html。](https://tika.apache.org/download.html)

*   下载这两个文件，设置 jar 文件的类路径。

*   解压源代码 zip 文件夹，打开 tika-app 文件夹。

*   在提取的文件夹“tika-1.6\tika-app\src\main\java\org\apache\Tika\gui”中，您将看到两个类文件：**ParsingTransferHandler.java**和**TikaGUI.java**。

*   编译两个类文件并执行 TikaGUI.java 类文件，它会打开以下窗口。

![打开窗户](img/efcbafe881550839a619f8c7c76da575.png)

现在让我们看看如何使用 Tika GUI。

在 GUI 上，单击“打开”，浏览并选择要提取的文件，或将其拖到窗口的空白处。

Tika 提取文件内容并以五种不同的格式显示，即：元数据、格式化文本、纯文本、主要内容和结构化文本。您可以选择任何您想要的格式。

同样，您也可以在“tika-1.6\tikaapp\src\main\java\org\apache\tika\cli”文件夹中找到 CLI 类。

下图显示了 Tika 的功能。当我们将图像放到 GUI 上时，Tika 会提取并显示其元数据。

![图形用户界面](img/df9ccf2951df4c193216d0ee6a32df51.png)