# Ruby on Rails 2.1 - 安装

* * *

要使用 Ruby on Rails 框架开发 Web 应用程序，您需要安装以下软件 -

*   Ruby
*   Rails 框架
*   网络服务器
*   数据库系统

我们假设您已经在计算机上安装了 Web 服务器和数据库系统。您始终可以使用 WEBrick Web 服务器，它随 Ruby 标准安装一起提供。然而，大多数站点在生产中使用 Apache 或 lightTPD。

Rails 可与许多数据库系统配合使用，包括 MySQL、PostgreSQL、SQLite、Oracle、DB2 和 SQL Server。请参阅相应的数据库系统设置手册来设置您的数据库。

让我们看一下 Rails 框架在 Windows、Mac OS X 和 Linux 上的安装说明。

## Windows 上的 Rails 安装

首先，让我们检查一下您是否已经安装了 Ruby。打开命令提示符并输入**C:\> ruby​​ -v**。如果 Ruby 有响应，并且显示版本号为 1.8.6 或以上，则输入**C:\> gem --version**。如果没有收到错误，请跳到步骤 3。否则，我们将为 Ruby 进行全新安装。

*   **如果未安装 Ruby，请从ruby​​installer.rubyforge.org**下载安装包。按照**下载**链接操作，然后运行生成的安装程序。这是一个类似于**ruby​​186-25.exe 的**exe ，只需单击一下即可安装。您也可以安装所有内容。这是一个非常小的软件包，您还将随该软件包一起获得**RubyGems 。**

*   加载 RubyGems 后，您可以通过命令行安装所有 Rails 及其依赖项 -

```
C:\> gem install rails --include-dependencies

```

上面的命令可能需要一些时间来安装所有依赖项。确保在安装 gems 依赖项时已连接到互联网。

恭喜！您现在使用的是 Windows 上的 Rails。

**注意**- 如果您在上述安装中遇到任何问题，您可能没有最新版本的 Ruby 或其他 Gems。因此，只需发出以下命令，所有内容都会自动更新。

```
C:\> gem update

```

然后使用更新的 gem 尝试上面的命令。

## Mac OS X 上的 Rails 安装

*   首先，让我们检查一下您是否已经安装了 Ruby。打开命令提示符并输入**$ ruby​​ -v**。如果 Ruby 响应，并且显示版本号等于或高于 1.8.6，则跳到步骤 3。否则，我们将为 Ruby 进行全新安装。要安装 Ruby 的全新副本，下面的 Unix 说明应该会有所帮助。

*   接下来，您必须安装 RubyGems。访问**ruby​​gems.rubyforge.org**并点击下载链接。OS X 通常会为您解压存档文件，因此您所要做的就是导航到下载的目录并（在终端应用程序中）键入以下内容 -

```
tp> tar xzf rubygems-0.8.10.tar.gz
tp> cd rubygems-0.8.10
rubygems-0.8.10> sudo ruby setup.rb

```

*   现在，使用 RubyGems 安装 Rails。发出以下命令。

```
tp> sudo gem install rails --include-dependencies

```

上面的命令可能需要一些时间来安装所有依赖项。确保在安装 gems 依赖项时已连接到互联网。

恭喜！您现在在 Mac OS X 上使用 Rails。

**注意**- 如果您在上述安装中遇到任何问题，您可能没有最新版本的 Ruby 或其他 Gems。因此，只需发出以下命令，所有内容都会自动更新。

```
tp> sudo gem update

```

然后使用更新的 gems 尝试上述命令。

## Linux 上的 Rails 安装

*   首先，让我们检查一下您是否已经安装了 Ruby。打开命令提示符并输入**$ ruby​​ -v**。如果 Ruby 响应，并且显示版本号为 1.8.6 或以上，则跳到步骤 5。否则，我们将为 Ruby 进行全新安装。

*   [从www.ruby-lang.org](https://www.ruby-lang.org/en/)下载 ruby​​-xyztar.gz

*   解压发行版，然后进入顶级目录。

*   按如下方式进行通常的开源构建 -

```
tp> tar -xzf ruby-x.y.z.tar.gz
tp> cd ruby-x.y.z
ruby-x.y.z> ./configure
ruby-x.y.z> make
ruby-x.y.z> make test
ruby-x.y.z> make install

```

*   安装 RubyGems。访问**ruby​​gems.rubyforge.org**，然后点击**下载**链接。在本地获得该文件后，请在命令提示符下输入以下内容 -

```
tp> tar -xzf rubygems-x.y.z.tar.gz
tp> cd rubygems-x.y.z
rubygems-x.y.z> ruby setup.rb

```

*   现在使用 RubyGems 安装 Rails。仍在 shell 中，发出以下命令。

```
tp> gem install rails --include-dependencies

```

上面的命令可能需要一些时间来安装所有依赖项。确保在安装 gems 依赖项时已连接到互联网。

恭喜！您现在使用的是 Rails over Linux。

**注意**- 如果您在上述安装中遇到任何问题，您可能没有最新版本的 Ruby 或其他 Gems。因此，只需发出以下命令，所有内容都会自动更新。

```
tp> sudo gem update

```

然后使用更新的 gems 尝试上述命令。

## 保持 Rails 最新

假设您已经使用 RubyGems 安装了 Rails，那么保持其最新状态相对容易。发出以下命令 -

```
tp> gem update rails

```

这将自动更新您的 Rails 安装。下次重新启动应用程序时，它将选择最新版本的 Rails。发出此命令时，请确保您已连接到互联网。

## 安装验证

您可以验证一切是否按照您的要求进行设置。使用以下命令在Rails环境中创建一个*演示项目。*

```
tp> rails demo

```

**这将使用SQLite**数据库创建一个演示 Rails 项目。请注意，Rails 使用**SQLite**作为其默认数据库。

我们可以创建一个将使用**MySQL**数据库的应用程序。假设您的计算机上安装了**MySQL**数据库，请发出以下命令来创建将使用 MySQL 数据库的应用程序 -

```
tp> rails -d mysql demo

```

我们将在后续章节中讨论数据库设置部分。目前我们必须检查我们的环境是否设置正确。使用以下命令在您的计算机上运行*WEBrick* Web 服务器 -

```
tp> cd demo
demo> ruby script/server
=> Rails application started on http://0.0.0.0:3000
=> Ctrl-C to shutdown server; call with --help for options
[2007-02-26 09:16:43] INFO WEBrick 1.3.1
[2007-02-26 09:16:43] INFO ruby 1.8.2 (2004-08-24)...
[2007-02-26 09:16:43] INFO WEBrick::HTTPServer-start:pid=2836...
....

```

现在打开浏览器并输入以下地址文本框。

```
http://localhost:3000

```

您应该会收到类似“欢迎加入”或“恭喜”的消息。

## 如何升级？

如果您已经运行旧版本的 Rails，则将其升级到最新版本 2.1 的过程如下：

*   如果您想将应用程序迁移到 Rails 2.0，则应首先将其迁移到 Rails 1.2.6。

*   如果您的应用程序在 1.2.6 上运行良好且没有弃用警告，那么它很有可能在 2.0 上直接运行。

*   要完成升级，您必须升级提取。如果您使用*分页*，则需要安装*classic_pagination*插件。如果您使用*Oracle*，则需要安装*activerecordoracle-adapter* gem。