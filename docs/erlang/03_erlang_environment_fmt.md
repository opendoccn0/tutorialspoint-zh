# Erlang - 环境

现在，在开始使用 Erlang 之前，您需要确保系统上运行的是功能齐全的 Erlang 版本。本节将介绍 Erlang 在 Windows 机器上的安装及其后续配置，以开始使用 Erlang。

在继续安装之前，请确保满足以下系统要求。

**系统要求**

| 记忆 | 2 GB 内存（推荐） |
| 磁盘空间 | 没有最低要求。最好有足够的存储空间来存储将使用 Erlang 创建的应用程序。 |
| 操作系统版本 | Erlang 可以安装在 Windows、Ubuntu/Debian、Mac OS X 上。 |

## 下载 Erlang

要下载 Erlang，必须访问以下网址 - [www.erlang.org/downloads](https://www.erlang.org/downloads)。

此页面提供各种下载以及在 Linux 和 Mac 平台上下载和安装该语言所需的步骤。

![二郎下载](img/4db849c92e582060488182a689e7e8ab.png)

单击“OTP 18.3 Windows 32 位二进制文​​件”开始下载 Erlang Windows 安装文件。

## Erlang安装

以下步骤详细说明了如何在 Windows 上安装 Erlang -

**步骤 1** - 启动在前面部分中下载的安装程序。安装程序启动后，单击运行。

![Erlang安装](img/7f8d14ee0ddfc719fdf12141c4566b34.png)

**步骤 2** - 单击以下屏幕上的“下一步”接受将安装的默认组件。

![选择组件](img/71a261ded87e65201e8ac57d7494eba1.png)

**步骤 3** - 接受默认安装路径，然后单击下一步。

![安装路径](img/8b650d80512f4b207e1ebb659996f788.png)

**步骤 4** - 接受将创建的默认“开始”菜单项，然后单击“下一步”。

![开始菜单项](img/11b4b381103c65fd03f55b4c4a88db30.png)

**步骤 5** - 安装完成后，单击“关闭”完成安装。

![安装完成](img/0558dbd6a3f17b1bcbec7005a55b7d8a.png)

## Erlang配置

安装完成后，需要进行以下配置以确保Erlang开始在系统上运行。

| 操作系统 | 输出 |
| Windows | 追加字符串；C:\Program Files(x86)\erl7.2.1\bin 或 C:\Program Files\erl7.2.1\bin 到系统变量 PATH 的末尾。 |

如果您现在打开命令提示符并输入`erl`，您应该能够获得 `erl` 命令提示符。

![Erlang配置](img/0360cb5342186f03bf155e30e1e198cc.png)

恭喜，您现在已经在笔记本电脑上成功配置了 `erl`。

## 在流行的 IDE 上安装插件

Erlang 作为一种编程语言也可以在流行的 IDE 中使用，例如`Eclipse`和`IntelliJ`。让我们看看如何在这些 IDE 中获取所需的插件，以便您在使用 Erlang 时有更多选择。

### 在 Eclipse 中安装

**步骤 1** - 打开 `Eclipse` 并单击菜单项`Help → Install New Software`。

![在 Eclipse 中安装](img/e81c35ca7e6c9e65a8371e540aa33d7a.png)

**步骤 2** - 输入工作链接[https://download.erlide.org/update](https://download.erlide.org/update/)

然后单击添加。

![进入工作](img/26df39fcbd7216b08551c0c3903f2b04.png)

**步骤 3** - 然后系统将提示您输入插件的名称，输入名称为`Erlide`。单击“确定”。

![输入插件名称](img/2ac4c01646a7e8ee11ecde5bb2b21b8a.png)

**步骤 4** - 然后 `Eclipse` 将扫描提供的链接并获取所需的插件。检查插件并单击下一步。

![获取所需插件](img/b0c3e2d8fcaff47755325bc52e9aca28.png)

**步骤 5** - 在下一个对话框中，`Eclipse` 将显示将安装的所有组件。点击下一步。

![安装的组件](img/82289ee3947deaae46eb7557f398b938.png)

**步骤 6** - 在下一个对话框中，`Eclipse` 将只要求检查正在安装的组件。点击下一步。

![检查已安装的组件](img/f0d87d8e5cd865534092aa615dc8e22f.png)

**步骤 7** - 在下一个对话框中，您只需接受许可协议。最后，单击“完成”按钮。

![接受许可协议](img/193ecfc81afc345cad79689d031067aa.png)

然后安装将开始，完成后，它将提示您重新启动 `Eclipse`。

重新启动 `Eclipse` 后，当您创建项目时，您也将能够看到 Erlang 作为一个选项。

![Erlang 选项](img/e606c5cb623d5729a5d9496e34a3a097.png)

### 在 IntelliJ 中安装

请按照后续步骤在您的计算机上安装 `IntelliJ`。

**步骤 1** - 打开 `IntelliJ` 并单击配置 → 插件。

![智能](img/7150811c7dc07353fecc7a5741f890ea.png)

**步骤 2** - 在搜索框中输入 Erlang。您将在屏幕右侧看到 Erlang 插件。单击“安装”按钮。

![Erlang插件](img/f6664ab7c622107a34cb37a096cf7407.png)

**步骤 3** - 安装 Erlang 插件后，系统将提示您重新启动 IDE。

![重新启动IDE](img/5d53fd71b30b759f9aef7668b3f72608.png)

当您重新启动 IDE 并尝试创建新项目时，您将看到创建 Erlang 项目的选项。

![Erlang 项目选项](img/6d74d7ad28de5723a01302938607a960.png)