# Kotlin - 环境设置

* * *

## 安装 Kotlin 命令行编译器

Kotlin 的关键特性之一是它与 Java 具有互操作性，即您可以在同一应用程序中编写 Kotlin 和 Java 代码。与 Java 一样，Kotlin 也在 JVM 上运行，因此要直接在 Windows 上安装 Kotlin 并使用命令行使用它，您需要确保系统中安装了 JDK。

### 验证 Java 安装

验证 Java 安装 -

*   **打开命令提示符并使用javac version**命令验证当前的 Java 版本-

```
C:\Users\TP>javac -version
javac 1.8.0_261

```

如果您的系统中没有安装 Java，则会生成以下错误

```
C:\Users\Krishna Kasyap>javac -v
'javac' is not recognized as an internal or external command,
operable program or batch file.

```

您可以按照以下步骤安装JDK

### 安装JDK8

*   打开以下[Oracle Java 下载页面](https://www.oracle.com/in/java/technologies/javase-downloads.html)。
*   单击**Java SE 8部分下的****JDK 下载**链接。

**![JDK 科特林](img/079c1c29ce2442835e13cba056b6471d.png)

*   这将重定向到包含适用于各种平台的 JDK 软件的页面，选择所需的版本 (.exe) 并下载它。

![软件](img/e0cbc24078c747be4b64bb9917001ef6.png)

*   下载 JDK 文件后（假设我们已经下载了**jdk_windows-x64_bin.exe**），通过运行它开始安装。

![JDK文件](img/99a3af83e1f5a6f15ffbfa13ffcaa230.png)

*   默认情况下，Java 将安装在路径**C:\Program Files\Java\jdk1.8.0_301\**中，您可以通过单击“更改...”按钮来更改路径。

![Java开发](img/a39bc5fc7678b1e95d1190263bb0a9bc.png)

*   安装完成后单击**关闭**按钮。

![Java开发](img/f99f6363251a0659ba90a68a78ad574c.png)

### Kotlin 命令行编译器

Kotlin 命令行编译器可在[JetBrains Kotlin GitHub 发布页面](https://github.com/JetBrains/kotlin/releases/tag/v1.5.21)获取。

*   下载最新版本。
*   解压下载的文件并将其放入所需的文件夹中。
*   **下载文件夹的Bin**目录包含运行 Kotlin 的所有二进制文件。

![垃圾桶](img/bb46cfb89b8b3cfae66f25d0c0c868f6.png)

*   现在，将 Path 环境变量设置为此文件夹。

### 设置路径变量

*   右键单击我的电脑或此电脑，选择**属性**。

![路径变量](img/acf82b32fc5f952a94a565a002465d7a.png)

*   单击**高级系统设置**。

![高级系统设置](img/1c1e5488939c55a3ac273324efffc68d.png)

*   然后，单击**环境变量...**按钮。

![环境变量](img/9bd67e2c691f2703067b47fa422a868b.png)

*   在“环境变量”窗口的**“系统变量”**下，选择“路径”变量并使用**“编辑...”**按钮编辑变量。

![系统变量](img/356b6b716ff7c5d02fac0037f598f26d.png)

*   单击**“新建”**按钮，添加已安装的 JDK 的 bin 文件夹和 Kotlin 文件夹的路径。

![编辑](img/cd06ce762852b4592daf89244344e653.png)

要验证安装，请打开命令提示符并键入 java 或 javac 命令，如果安装成功，您可以看到如下所示的输出：

![命令提示符](img/92c833e0e1b90d89a5760da91383b4c4.png)

## 使用 IntelliJ IDEA 设置 Kotlin 环境

Kotlin 由 JetBrains 开发，该公司开发了 AppCode、CLion、DataGrip、DataSpell、GoLand、IntelliJ IDEA 等 IDE。

IntelliJ IDEA 内部捆绑了 Kotlin 插件。要开发 Kotlin，请下载并安装 IntelliJ。

要安装最新版本的 IntelliJ IDEA：

*   打开[JetBrains 下载页面](https://www.jetbrains.com/idea/download/#section=windows)，您可以下载免费的社区版。

![智能理念](img/d739685ef21846a782652118d783e9d9.png)

*   如果运行下载的文件，它将启动安装过程。

![IntelliJ安装](img/2cee1966e1a6afae32a78ecd534382a8.png)

*   通过提供所需的详细信息继续安装，并最终完成安装。

![捷脑公司](img/6db634a0aa178c790f3eae91e8980bf7.png)

*   IntelliJ 的“插件”选项卡显示所有可用的插件。默认情况下，Kotlin 插件是激活的，无论如何，如果它没有激活。打开插件选项卡，搜索 Kotlin 并安装它。

![插件选项卡](img/bac744ba1cea76b42eeee02afcd91ad6.png)

### 创建第一个应用程序

*   要创建第一个应用程序，请单击**NewProject**。

![首次申请](img/df24cf52bbdae1d2fc46fd4d213a36d6.png)

*   选择**Kotlin/JVM**并单击**Next**。

![虚拟机](img/a3075732bab4666ddc52c001e4b7ae80.png)

*   为项目命名并选择所需位置。

![申请样本](img/b1025c621c360358b7e615a78e7eb1d2.png)

*   现在，在 source(src) 文件夹下创建一个新的 Kotlin 文件，并将其命名为**Test**。

![测试](img/59dcb040bc0e28ce5a430ac61604fa3b.png)

*   您可以创建一个示例函数，如下所示。您可以通过按**Ctrl + Shift + F10**来运行它。

![示例功能](img/7eee4ffdf347671a3fb9b34e21eb11da.png)

## 使用Eclipse设置Kotlin环境

您也可以在 Eclipse 中执行 Kotlin 程序，您需要在系统中安装**“Eclipse IDE for Java Developers” 。**为此，请按照以下步骤操作。

*   从页面下载最新版本的 eclipse 安装程序：[https://www.eclipse.org/downloads/](https://www.eclipse.org/downloads/)

![蚀](img/3c27b1385828c9daac6860b786504468.png)

*   运行下载的文件并单击**适用于 Java 开发人员的 Eclipse IDE**。

![Eclipse 安装](img/457727dd646383bc9da77d45bf739d75.png)

*   选择安装目录并点击安装。

![目录](img/81f9691c5b1119ddc7f3c035a3f47153.png)

*   打开 eclipse，在**Help**菜单中选择**Eclipse Marketplace**。

![工作空间](img/430fbc3f31eb381188b3ddd877fc10a3.png)

*   搜索**Kotlin**并检查所有匹配项，当找到 Kotlin 时，单击**Install**。

![市场](img/5153b5505b1c707f6b917b4f1a9583c7.png)

### 在 eclipse 中创建 Kotlin 应用程序

在 Eclipse 中安装 Kotlin 插件后，即可创建您的第一个应用程序。

*   在**“文件”**菜单中单击**“项目”**。

![项目](img/dbb506b3ed47fd5c7abc7408ff152ec9.png)

*   这将带您进入选择**向导**。在**Kotlin**（下拉菜单）下，单击选择**“Kotlin Project”**，然后单击**“Next”**按钮。

![新项目](img/4c3992c2495b0c8c135b633aadb85606.png)

*   然后，输入所需的应用程序名称并单击“下一步”。

![新项目1](img/316f3859828c13aeb0a7ec4fd28e4780.png)

*   右键单击创建的项目的**src**文件夹，然后单击**other**。

![来源](img/3c0ca2aacda0f9bb45aa4f0ed8d939a2.png)

*   选择**Kotlin**文件向导，单击**“下一步”**并将文件命名为**Hello.kt**。

![科特林文件](img/e541d6233cf34a7abf8cddd140652fd0.png)

您的开发环境现已准备就绪。继续在“Hello.kt”文件中添加以下代码。

```
fun main(args: Array) {
   println("Hello, World!")
} 
```

将其作为 Kotlin 应用程序运行，并在控制台中查看输出，如以下屏幕截图所示。为了更好地理解和可用性，我们将使用我们的编码基础工具。

![应用](img/157dc1fce817c964232fab6059c5440a.png)**