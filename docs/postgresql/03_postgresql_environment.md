# PostgreSQL - 环境设置

* * *

要开始了解 PostgreSQL 基础知识，首先让我们安装 PostgreSQL。本章介绍如何在 Linux、Windows 和 Mac OS 平台上安装 PostgreSQL。

## 在 Linux/Unix 上安装 PostgreSQL

按照给定的步骤在 Linux 计算机上安装 PostgreSQL。在继续安装之前，请确保您以**root**身份登录。

*   [从EnterpriseDB](https://www.enterprisedb.com/products-services-training/pgdownload)中选择您想要的 PostgreSQL 版本号以及尽可能准确的平台

*   我为我的 64 位 CentOS-6 机器下载了**postgresql-9.2.4-1-linux-x64.run 。**现在，让我们执行如下 -

```
[root@host]# chmod +x postgresql-9.2.4-1-linux-x64.run
[root@host]# ./postgresql-9.2.4-1-linux-x64.run
------------------------------------------------------------------------
Welcome to the PostgreSQL Setup Wizard.

------------------------------------------------------------------------
Please specify the directory where PostgreSQL will be installed.

Installation Directory [/opt/PostgreSQL/9.2]:

```

*   启动安装程序后，它会询问您一些基本问题，例如安装位置、将使用数据库的用户的密码、端口号等。因此，除了密码之外，请将所有这些都保留为默认值，您可以提供密码根据您的选择。它将在您的 Linux 计算机上安装 PostgreSQL 并显示以下消息 -

```
Please wait while Setup installs PostgreSQL on your computer.

 Installing
 0% ______________ 50% ______________ 100%
 #########################################

-----------------------------------------------------------------------
Setup has finished installing PostgreSQL on your computer.

```

*   请按照以下安装后步骤创建数据库 -

```
[root@host]# su - postgres
Password:
bash-4.1$ createdb testdb
bash-4.1$ psql testdb
psql (8.4.13, server 9.2.4)

test=#

```

*   如果 postgres 服务器没有运行，您可以使用以下命令启动/重新启动它 -

```
[root@host]# service postgresql restart
Stopping postgresql service:                               [  OK  ]
Starting postgresql service:                               [  OK  ]

```

*   如果您的安装正确，您将看到 PotsgreSQL 提示符**test=#**，如上所示。

## 在 Windows 上安装 PostgreSQL

按照给定的步骤在 Windows 计算机上安装 PostgreSQL。确保您在安装时已关闭第三方防病毒软件。

*   [从EnterpriseDB](https://www.enterprisedb.com/products-services-training/pgdownload#windows)中选择您想要的 PostgreSQL 版本号以及尽可能准确的平台

*   我为以 32 位模式运行的 Windows PC 下载了 postgresql-9.2.4-1-windows.exe，因此让我们以管理员身份运行**postgresql-9.2.4-1-windows.exe**来安装 PostgreSQL。选择您想要安装它的位置。默认情况下，它安装在 Program Files 文件夹中。

![postgresql安装目录](img/66a1e3b3e44d2cc861d854ebeebd2322.png)

*   安装过程的下一步是选择存储数据的目录。默认情况下，它存储在“data”目录下。

![postgresql安装数据目录](img/c345e769060636dad8378ca9b7079656.png)

*   接下来，安装程序要求输入密码，因此您可以使用您喜欢的密码。

![postgresql安装密码](img/f48abc9ac67fec02c8078b2456cda7a5.png)

*   下一步; 将端口保留为默认值。

![postgresql 安装端口](img/6d15a0cd269e1d913f3f560b5e4ce3f7.png)

*   在下一步中，当询问“区域设置”时，我选择了“英语，美国”。

*   在系统上安装 PostgreSQL 需要一段时间。安装过程完成后，您将看到以下屏幕。取消选中该复选框并单击“完成”按钮。

![postgresql安装完成](img/27de4675515d3fe300a6d89e263769b0.png)

安装过程完成后，您可以从 PostgreSQL 9.2 下的程序菜单访问 pgAdmin III、StackBuilder 和 PostgreSQL shell。

## 在 Mac 上安装 PostgreSQL

按照给定的步骤在 Mac 计算机上安装 PostgreSQL。在继续安装之前，请确保您以**管理员**身份登录。

*   [选择EnterpriseDB](https://www.enterprisedb.com/products-services-training/pgdownload)上提供的适用于 Mac OS 的 PostgreSQL 的最新版本号

*   我为运行 OS X 版本 10.8.3 的 Mac 操作系统下载了**postgresql-9.2.4-1-osx.dmg 。**现在，让我们在 finder 中打开 dmg 映像，然后双击它，这将在以下窗口中为您提供 PostgreSQL 安装程序 -

![Mac 上安装 postgresql](img/91d372df3d4ef5e0a1576f3f901e66e5.png)

*   接下来，单击**postgres-9.2.4-1-osx**图标，这将给出警告消息。接受警告并继续进行进一步安装。它将要求输入管理员密码，如以下窗口所示 -

![Mac 上的 postgresql 密码](img/e8f80da9d70b44a507c35c8c05a86249.png)

输入密码，继续安装，完成此步骤后，重新启动 Mac 计算机。如果您没有看到以下窗口，请重新开始安装。

![Postgresql 在 Mac 上开始安装](img/c2551ceee272c682df1f7c453fbc196e.png)

*   启动安装程序后，它会询问您一些基本问题，例如安装位置、将使用数据库的用户的密码、端口号等。因此，除了您可以提供的密码外，请将所有这些都保留为默认值根据您的选择。它将在您的 Mac 计算机上的应用程序文件夹中安装 PostgreSQL，您可以检查该文件夹 -

![Mac 上的 Postgresql 应用程序](img/3d53b1bde2d3ae940500926bfb67357c.png)

*   现在，您可以启动任何程序。让我们从 SQL Shell 开始。当您启动 SQL Shell 时，只需使用它显示的所有默认值，但输入您在安装时选择的密码除外。如果一切顺利，那么您将进入 postgres 数据库，并且将显示**postgress#**提示符，如下所示 -

![Mac 上的 Postgresql SQL Shell](img/49e97873fa36d57f267e7ebd7c93b218.png)

恭喜！！！现在您的环境已准备好，可以开始 PostgreSQL 数据库编程了。