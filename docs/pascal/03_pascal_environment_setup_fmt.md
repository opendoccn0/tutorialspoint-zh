# Pascal - 环境设置

有多种 Pascal 编译器和解释器可供一般使用。其中包括：

*   `Turbo Pascal` - 提供一个 IDE 和编译器，用于在 CP/M、CP/M-86、DOS、Windows 和 Macintosh 上运行 Pascal 程序。
*   `Delphi` - 提供用于运行 Object Pascal 的编译器，并为 32 位和 64 位 Windows 操作系统以及 32 位 Mac OS X 和 iOS 生成本机代码。Embarcadero 计划建立对 Linux 和 Android 操作系统的支持。
*   `Free Pascal` - 它是一个用于运行 Pascal 和 Object Pascal 程序的免费编译器。`Free Pascal` 编译器是 32 位和 64 位 `Turbo Pascal` 和 `Delphi` 兼容的 Pascal 编译器，适用于 Linux、Windows、OS/2、FreeBSD、Mac OS X、DOS 和其他几个平台。
*   `Turbo51` - 它是用于 8051 系列微控制器的免费 Pascal 编译器，具有 `Turbo Pascal 7` 语法。
*   `Oxygene` - 它是适用于 .NET 和 Mono 平台的 Object Pascal 编译器。
*   `GNU Pascal (GPC)` - 它是一个 Pascal 编译器，由 GNU 编译器集合的前端组成。

我们将在这些教程中使用 `Free Pascal`。您可以从以下链接下载适合您的操作系统的 `Free Pascal`：[下载 Free Pascal](https://www.freepascal.org/download.var)

## 在 Linux 上安装 Free Pascal

`Free Pascal` 的 Linux 发行版有三种形式：

*   `tar.gz` 版本，也可以作为单独的文件提供。
*   `.rpm`（红帽软件包管理器）版本。
*   `.deb`（Debian）版本。

`.rpm` 版本的安装代码：

```
rpm -i fpc-X.Y.Z-N.ARCH.rpm
```

其中 `XYZ` 是 `.rpm` 文件的版本号，`ARCH` 是支持的体系结构之一（`i386`、`x86_64` 等）。

Debian 版本（如 Ubuntu）的安装代码：

```
dpkg -i fpc-XXX.deb
```

其中 `XXX` 是 `.deb` 文件的版本号。

详细信息请阅读：[Free Pascal 安装指南](https://www.freepascal.org/docs-html/user/usersu5.html)

## 在 Mac 上安装 Free Pascal

如果您使用 Mac OS X，使用 `Free Pascal` 最简单的方法是从 Apple 网站下载 `Xcode` 开发环境并按照简单的安装说明进行操作。设置 `Xcode` 后，您将能够使用 `Free Pascal` 编译器。

## 在 Windows 上安装 Free Pascal

对于 Windows，您将下载 Windows 安装程序 `setup.exe`。这是一个常用的安装程序。您需要执行以下安装步骤：

*   选择一个目录。
*   选择要安装的包的部分。
*   您可以选择将 `.pp` 或 `.pas` 扩展名与 `Free Pascal IDE` 关联。

详细信息请阅读：[Free Pascal 安装指南](https://www.freepascal.org/docs-html/user/usersu3.html)

## 文本编辑器

这将用于输入您的程序。少数编辑器的示例包括 Windows 记事本、操作系统编辑命令、`Brief`、`Epsilon`、`EMACS` 和 `vim` 或 `vi`。

文本编辑器的名称和版本可能因不同操作系统而异。例如，记事本将在 Windows 上使用，`vim` 或 `vi` 可以在 Windows 以及 Linux 或 UNIX 上使用。

您使用编辑器创建的文件称为源文件，包含程序源代码。Pascal 程序的源文件通常以扩展名 `.pas` 命名。

在开始编程之前，请确保您有一个文本编辑器，并且您有足够的经验来编写计算机程序、将其保存在文件中、编译并最终执行它。