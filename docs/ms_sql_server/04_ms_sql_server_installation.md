# MS SQL Server - 安装

* * *

SQL Server 支持两种类型的安装 -

*   独立式
*   基于集群

## 支票

*   检查服务器的 RDP 访问。
*   检查服务器的操作系统位、IP、域。
*   检查您的帐户是否在管理员组中以运行 setup.exe 文件。
*   软件位置。

## 要求

*   哪个版本、版本、SP 和修补程序（如果有）。
*   数据库引擎、代理、SSAS、SSIS、SSRS（如果有）的服务帐户。
*   命名实例名称（如果有）。
*   二进制文件、系统、用户数据库的位置。
*   认证方式。
*   排序规则设置。
*   功能列表。

## 2005年的先决条件

*   设置支持文件。
*   .net框架2.0。
*   SQL Server 本机客户端。

## 2008&2008R2 的先决条件

*   设置支持文件。
*   .net框架3.5 SP1。
*   SQL Server 本机客户端。
*   Windows 安装程序 4.5/更高版本。

## 2012年和2014年的先决条件

*   设置支持文件。
*   .net框架4.0。
*   SQL Server 本机客户端。
*   Windows 安装程序 4.5/更高版本。
*   Windows PowerShell 2.0。

## 安装步骤

**步骤 1 - 从**[http://www.microsoft.com/download/en/details.aspx?id=29066](http://www.microsoft.com/download/en/details.aspx?id=29066)下载评估版

下载软件后，根据您的下载（32 位或 64 位）选项，将提供以下文件。

ENU\x86\SQLFULL_x86_ENU_Core.box

ENU\x86\SQLFULL_x86_ENU_Install.exe

ENU\x86\SQLFULL_x86_ENU_Lang.box

**或者**

ENU\x86\SQLFULL_x64_ENU_Core.box

ENU\x86\SQLFULL_x64_ENU_Install.exe

ENU\x86\SQLFULL_x64_ENU_Lang.box

**注**- X86（32 位）和 X64（64 位）

**步骤 2** - 双击“SQLFULL_x86_ENU_Install.exe”或“SQLFULL_x64_ENU_Install.exe”，它将分别在“SQLFULL_x86_ENU”或“SQLFULL_x86_ENU”文件夹中提取安装所需的文件。

**步骤 3** - 单击“SQLFULL_x86_ENU”或“SQLFULL_x64_ENU_Install.exe”文件夹，然后双击“SETUP”应用程序。

为了便于理解，这里我们使用了 SQLFULL_x64_ENU_Install.exe 软件。

**步骤 4** - 单击“设置”应用程序后，将打开以下屏幕。

![设置](img/2d6d136aed835b9fecc2b51088dc8130.png)

**步骤 5** - 单击上述屏幕左侧的安装。

![安装](img/44a5f1d15906bb9d277858acbbf4e98c.png)

**步骤 6** - 单击上面屏幕上右侧的第一个选项。将打开以下屏幕。

![支持规则](img/763a5c3de6cfa9b580e924c0c3eddb99.png)

**步骤 7** - 单击“确定”，弹出以下屏幕。

![设置规则](img/2aff2f1e7ca75ea91fa4297bcde57d9f.png)

**步骤 8** - 单击下一步以获取以下屏幕。

![产品密钥](img/7a0bdee8bec28d11e2210fa0daf1b7ba.png)

**步骤 9** - 确保检查产品密钥选择，然后单击下一步。

![许可条款](img/64a435367729a3d37c5ec45ce63661c1.png)

**步骤 10** - 选择复选框以接受许可证选项，然后单击下一步。

![设置角色](img/ad8670ef43bc0a3dd9459b13725fe7f4.png)

**步骤 11** - 选择 SQL Server 功能安装选项，然后单击下一步。

![特征选择](img/da28775763d95187c4c684be885f5c66.png)

**步骤 12** - 选择数据库引擎服务复选框，然后单击下一步。

![实例配置](img/8366537ec6842f38447932709ea90c5e.png)

**步骤 13** - 输入命名实例（这里我使用 TestInstance），然后单击“下一步”。

![磁盘空间](img/91fc7e966a919192a20bcee0d74bdde0.png)

**步骤 14** - 单击上面屏幕上的下一步，然后出现以下屏幕。

![服务器配置](img/949cc672e30beef94fa2f6ccc91520be.png)

**步骤 15** - 为上面列出的服务选择服务帐户名称和启动类型，然后单击排序。

![配置](img/ee62aecc7917f7050b805551ba9b6056.png)

**步骤 16** - 确保选中正确的排序规则选择，然后单击下一步。

![数据库引擎](img/b400bc038eb6e313c2b4bb89b2339d5b.png)

**步骤 17** - 确保选中身份验证模式选择和管理员，然后单击数据目录。

![数据库配置](img/b57d714e487a5927eb974059ea8a1162.png)

**步骤 18** - 确保选择上述目录位置，然后单击下一步。出现以下屏幕。

![错误报告](img/ebdbad83cc642d9b8000d68b9afd3b8d.png)

**步骤 19** - 单击上面屏幕上的“下一步”。

![安装配置](img/5dd86458f2023d78d96892e6c5e50dda.png)

**步骤 20** - 单击上面屏幕上的“下一步”以获取以下屏幕。

![准备安装](img/79652a27bb7d743d95ea4e8d06a32558.png)

**步骤 21** - 确保正确检查上述选择并单击安装。

![完全的](img/00097af457d2dc1cb12657b93834f99a.png)

如上图所示，安装成功。单击“关闭”完成。