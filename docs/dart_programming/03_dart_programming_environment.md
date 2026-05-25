# Dart 编程 - 环境

* * *

本章讨论在 Windows 平台上设置 Dart 的执行环境。

## 使用 DartPad 在线执行脚本

您可以使用[https://dartpad.dartlang.org/](https://dartpad.dartlang.org/)上的在线编辑器在线测试您的脚本。Dart 编辑器执行脚本并显示 HTML 和控制台输出。在线编辑器附带一组预设的代码示例。

**Dartpad**编辑器的屏幕截图如下 -

![飞镖板](img/2ac79c5af65f92300598509b48a63940.png)

Dartpad 还允许以更严格的方式进行编码。这可以通过检查编辑器右下角的强模式选项来实现。强模式有助于 -

*   更强的静态和动态检查
*   惯用的 JavaScript 代码生成可实现更好的互操作性。

您可以使用 Dartpad 尝试以下示例

[*现场演示*](http://tpcg.io/t1xOq0) *```
void main() { 
   print('hello world'); 
}

```

该代码将显示以下输出

```
hello world

```

## 设置本地环境

在本节中，让我们看看如何设置本地环境。

### 使用文本编辑器

一些编辑器的示例包括 Windows Notepad、Notepad++、Emacs、vim 或 vi 等。不同操作系统的编辑器可能有所不同。源文件通常以扩展名“.dart”命名。

### 安装Dart SDK

Dart 当前的稳定版本是**1.21.0**。dart **sdk**可以从以下位置下载 -

*   [https://www.dartlang.org/install/archive](https://www.dartlang.org/install/archive/)

*   [http://www.gekorm.com/dart-windows/](http://www.gekorm.com/dart-windows/)

下面给出了 Dart SDK 安装的屏幕截图 -

![飞镖安装](img/51d58c8d1d2852c58c479f862ac82ae2.png)

完成 SDK 安装后，将 PATH 环境变量设置为 -

```
<dart-sdk-path>\bin 

```

### 验证安装

要验证 Dart 是否已成功安装，请打开命令提示符并输入以下命令 -

```
Dart 

```

如果安装成功，会显示dart运行时。

## IDE支持

许多 IDE 支持使用 Dart 编写脚本。示例包括Jet Brains 的**Eclipse、IntelliJ**和**WebStorm 。**

**下面给出了使用WebStrom IDE**配置 Dart 环境的步骤。

### 安装WebStorm

WebStorm 的安装文件可以从 https://www.jetbrains.com/webstorm/download/#section=windows-version 下载[。](https://www.jetbrains.com/webstorm/download/#section=windows-version)

WebStorm 安装文件适用于 Mac OS、Windows 和 Linux。

下载安装文件后，请按照以下步骤操作 -

*   安装Dart SDK：参考上面列出的步骤

*   创建新的 Dart 项目并配置 Dart 支持

*   要创建一个新的 Dart 项目，

    *   从欢迎屏幕中单击**“创建新项目”**

    *   在下一个对话框中，单击**Dart**

*   如果没有为**Dart SDK**路径指定值，则提供 SDK 路径。例如，SDK路径可以是**<dart安装目录>/dart/dartsdk**。

## 将 Dart 文件添加到项目中

将 Dart 文件添加到项目中 -

*   右键单击项目
*   新建 → Dart 文件
*   输入 Dart 脚本的名称

WebStorm 编辑器的屏幕截图如下 -

![飞镖文件](img/0300166dd5a5e429bd6e4f948e1b0d03.png)

## dart2js 工具

**dart2js**工具将 Dart 代码编译为 JavaScript。将 Dart 代码编译为 JS 可以在不支持 Dart VM 的浏览器上运行 Dart 脚本。

dart2js 工具作为 Dart SDK 的一部分提供，可以在**/dartsdk/bin 文件夹**中找到。

要将 Dart 编译为 JavaScript，请在​​终端中输入以下命令

```
dart2js - - out = <output_file>.js  <dart_script>.dart

```

此命令生成一个文件，其中包含与 Dart 代码等效的 JavaScript。有关使用此实用程序的完整教程可以在 Dart 官方网站上找到。*