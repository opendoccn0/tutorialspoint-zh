# Rust - 环境设置

* * *

**通过rustup**可以轻松安装 Rust ，这是一个基于控制台的工具，用于管理 Rust 版本和相关工具。

## 在 Windows 上安装

让我们学习如何在 Windows 上安装 RUST。

*   要在 Windows 上运行 Rust 程序，必须安装带有 C++ 工具的 Visual Studio 2013 或更高版本。首先，从这里下载Visual Studio [VS 2013 Express](https://download.microsoft.com/download/2/5/5/255DCCB6-F364-4ED8-9758-EF0734CA86B8/vs2013.3_dskexp_ENU.iso)

*   下载并安装适用于 Windows 的**rustup**工具。**rustup-init.exe**可在此处下载 - [Rust Lang](https://www.rust-lang.org/tools/install)

*   双击**rustup-init.exe**文件。单击后，将出现以下屏幕。

![在 Windows 上安装](img/8cba27a68b755ee0da0a9adea3e1ba5c.png)

*   按*Enter 键*进行默认安装。安装完成后，将出现以下屏幕。

![安装完成](img/10d76197c6b456bd9c9b66a5d89e01ed.png)

*   从安装屏幕可以清楚地看出，Rust 相关文件存储在该文件夹中 -

    C:\Users\{PC}\.cargo\bin

该文件夹的内容是 -

```
cargo-fmt.exe
cargo.exe
rls.exe
rust-gdb.exe
rust-lldb.exe
rustc.exe // this is the compiler for rust
rustdoc.exe
rustfmt.exe
rustup.exe

```

*   **Cargo**是 Rust 的包管理器。要验证**货物**是否已安装，请执行以下命令 -

```
C:\Users\Admin>cargo -V
cargo 1.29.0 (524a578d7 2018-08-05)

```

*   Rust 的编译器是**rustc**。要验证编译器版本，请执行以下命令 -

```
C:\Users\Admin>cargo -V
cargo 1.29.0 (524a578d7 2018-08-05)

```

## Linux/Mac 上的安装

要在 Linux 或 macOS 上安装**rustup**，请打开终端并输入以下命令。

```
$ curl https://sh.rustup.rs -sSf | sh

```

该命令下载脚本并开始安装**rustup**工具，该工具将安装 Rust 的最新稳定版本。系统可能会提示您输入密码。如果安装成功，将出现以下行 -

```
Rust is installed now. Great!

```

下次登录后，安装脚本会自动将 Rust 添加到系统路径中。要立即开始使用 Rust 而无需重新启动终端，请在 shell 中运行以下命令以手动将 Rust 添加到系统路径 -

```
$ source $HOME/.cargo/env

```

或者，您可以将以下行添加到 ~/.bash_profile 中 -

```
$ export PATH="$HOME/.cargo/bin:$PATH"

```

**注意**- 当您尝试编译 Rust 程序并收到指示链接器无法执行的错误时，这意味着您的系统上未安装链接器，您需要手动安装链接器。

## 使用 RUST 教程点编码基础

读取-评估-打印循环 (REPL) 是一种易于使用的交互式 shell，用于编译和执行计算机程序。如果您想在浏览器中在线编译和执行 Rust 程序，请使用 Tutorialspoint [Coding Ground](/compile_rust_online.php)。