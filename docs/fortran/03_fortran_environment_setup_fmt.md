# Fortran - 环境设置

* * *

## 在 Windows 中设置 Fortran

G95 是 GNU Fortran 多架构编译器，用于在 Windows 中设置 Fortran。windows版本在windows下使用MingW模拟unix环境。安装程序会处理此问题并自动将 `g95` 添加到 Windows `PATH` 变量中。

[您可以从这里](https://www.fortran.com/the-fortran-company-homepage/whats-new/g95-windows-download/)获取G95的稳定版本

![安装程序设置](img/69cec5d567fa56ce55c84f389e8c95e4.png)

![迷你安装程序设置](img/77cffb2287d04c7c3d138301f93c9f66.png)

## 如何使用G95

在安装过程中，如果您选择“推荐”选项，`g95`会自动添加到您的 `PATH` 变量中。这意味着您只需打开一个新的命令提示符窗口并输入`g95`即可启动编译器。下面找到一些基本命令来帮助您入门。

| 先生编号 | 命令与说明 |
| --- | --- |
| 1 | `g95 –c 你好.f90`将 `hello.f90` 编译为名为 `hello.o` 的目标文件 |
| 2 | `g95你好.f90`编译 `hello.f90` 并将其链接以生成可执行文件 `a.out` |
| 3 | `g95 -c h1.f90 h2.f90 h3.f90`编译多个源文件。如果一切顺利，目标文件 `h1.o`、`h2.o` 和 `h3.o` 将被创建 |
| 4 | `g95 -o 你好 h1.f90 h2.f90 h3.f90`编译多个源文件并将它们链接到一个名为“hello”的可执行文件 |

### G95 的命令行选项

```
-c Compile only, do not run the linker.
-o Specify the name of the output file, either an object file or the executable.
```

可以一次指定多个源文件和目标文件。Fortran 文件由以`.f`、`.F`、`.for`、`.FOR`、`.f90`、`.F90`、`.f95`、`.F95`、`.f95`、`.f03`和`.F03`结尾的名称表示。可以指定多个源文件。也可以指定目标文件并将其链接以形成可执行文件。