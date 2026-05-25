# Arduino - 安装

* * *

了解了 Arduino UNO 板的主要部分后，我们准备学习如何设置 Arduino IDE。一旦我们了解了这一点，我们就准备好将我们的程序上传到 Arduino 板上了。

在本节中，我们将通过简单的步骤学习如何在计算机上设置 Arduino IDE 并准备开发板通过 USB 线接收程序。

**步骤 1** - 首先，您必须拥有 Arduino 板（您可以选择您最喜欢的板）和 USB 电缆。如果您使用 Arduino UNO、Arduino Duemilanove、Nano、Arduino Mega 2560 或 Diecimila，您将需要一根标准 USB 电缆（A 插头到 B 插头），您可以将其连接到 USB 打印机，如下图所示。

![USB电缆](img/b7a252d236c6463c705bb466e1f81f6c.png)

如果您使用 Arduino Nano，则需要一根 A 转 Mini-B 电缆，如下图所示。

![迷你电缆](img/9abd70e6b3ce968fe68afe4ea6f7d771.png)

**第 2 步 - 下载 Arduino IDE 软件。**

您可以从Arduino 官方网站的[下载页面](https://www.arduino.cc/en/Main/Software)获取不同版本的 Arduino IDE 。您必须选择与您的操作系统（Windows、IOS 或 Linux）兼容的软件。文件下载完成后，解压缩该文件。

![打开 Arduino Nightly Windows](img/2dcc183a97bfc5b7a4b08e3049c7df45.png)

**步骤 3 - 给你的主板上电。**

Arduino Uno、Mega、Duemilanove 和 Arduino Nano 自动从计算机的 USB 连接或外部电源获取电力。如果您使用的是 Arduino Diecimila，则必须确保该板配置为从 USB 连接获取电源。电源通过跳线来选择，跳线是一小块塑料，安装在 USB 和电源插孔之间的三个引脚中的两个上。检查它是否位于最靠近 USB 端口的两个引脚上。

使用 USB 电缆将 Arduino 板连接到计算机。绿色电源 LED（标记为 PWR）应发光。

**第 4 步 - 启动 Arduino IDE。**

下载 Arduino IDE 软件后，您需要解压该文件夹。在该文件夹内，您可以找到带有无限标签的应用程序图标（application.exe）。双击该图标启动 IDE。

![启动 Arduino IDE](img/e9675f2fd672b6de8d10088c747ccaf4.png)

**步骤 5 - 打开您的第一个项目。**

软件启动后，您有两个选择 -

*   创建一个新项目。
*   打开现有的项目示例。

要创建新项目，请选择“文件”→ **“新建”**。

![编辑文件](img/fbe2fd72a402c54f4d0e1beef055f214.png)

要打开现有项目示例，请选择文件 → 示例 → 基础知识 → Blink。

![开放项目](img/3747c4cedd53121bfceeed16a7d832ac.png)

**在这里，我们仅选择名为Blink 的**示例之一。它会延迟一段时间打开和关闭 LED。您可以从列表中选择任何其他示例。

**第 6 步 - 选择您的 Arduino 板。**

为了避免在将程序上传到开发板时出现任何错误，您必须选择正确的 Arduino 开发板名称，该名称与连接到计算机的开发板相匹配。

转到工具 → 板并选择您的板。

![选择主板](img/f0dc40e3eedf349baa4b55d8acce0da2.png)

这里，我们根据我们的教程选择了Arduino Uno板，但您必须选择与您使用的板相匹配的名称。

**步骤 7 - 选择您的串行端口。**

选择Arduino板的串口设备。转到**工具 → 串行端口**菜单。这可能是 COM3 或更高版本（COM1 和 COM2 通常为硬件串行端口保留）。要找到答案，您可以断开 Arduino 板的连接并重新打开菜单，消失的条目应该是 Arduino 板的条目。重新连接板并选择该串行端口。

![串行端口](img/4cbf50f4362e0fc10b8fea84901eb8fa.png)

**步骤 8 - 将程序上传到您的主板。**

在解释如何将程序上传到开发板之前，我们必须演示 Arduino IDE 工具栏中出现的每个符号的功能。

![上传程序](img/5ca3dfc56932388c00c27ce4551395f2.png)

**A** - 用于检查是否有任何编译错误。

**B** - 用于将程序上传到 Arduino 板。

**C** - 用于创建新草图的快捷方式。

**D** - 用于直接打开示例草图之一。

**E** - 用于保存您的草图。

**F** - 串行监视器用于从板接收串行数据并将串行数据发送到板。

现在，只需单击环境中的“上传”按钮即可。等待几秒钟；您将看到板上的 RX 和 TX LED 闪烁。如果上传成功，状态栏中将显示“上传完成”消息。

**注意**- 如果您有 Arduino Mini、NG 或其他板，则需要在单击 Arduino 软件上的上传按钮之前立即按下板上的重置按钮。