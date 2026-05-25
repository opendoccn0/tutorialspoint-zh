# Elixir - 环境

* * *

为了运行 Elixir，您需要在系统上进行本地设置。

要安装 Elixir，您首先需要 Erlang。在某些平台上，Elixir 软件包附带了 Erlang。

## 安装 Elixir

现在让我们了解 Elixir 在不同操作系统中的安装。

### Windows 设置

要在 Windows 上安装 Elixir，请从[https://repo.hex.pm/elixirwebsetup.exe](https://repo.hex.pm/elixirwebsetup.exe)下载安装程序，然后单击**“下一步”**继续完成所有步骤。您将在本地系统上找到它。

如果您在安装时遇到任何问题，可以查看[此页面](https://elixir-lang.org/install.html)以获取更多信息。

### Mac 设置

如果您安装了 Homebrew，请确保它是最新版本。要更新，请使用以下命令 -

```
brew update

```

现在，使用下面给出的命令安装 Elixir -

```
brew install elixir

```

### Ubuntu/Debian 设置

在 Ubuntu/Debian 设置中安装 Elixir 的步骤如下 -

添加 Erlang 解决方案存储库 -

```
wget https://packages.erlang-solutions.com/erlang-solutions_1.0_all.deb && sudo 
dpkg -i erlang-solutions_1.0_all.deb 
sudo apt-get update 

```

安装 Erlang/OTP 平台及其所有应用程序 -

```
sudo apt-get install esl-erlang 

```

安装 Elixir -

```
sudo apt-get install elixir

```

### 其他 Linux 发行版

如果您有任何其他 Linux 发行版，请访问[此页面](https://elixir-lang.org/install.html)在您的本地系统上设置 Elixir。

## 测试设置

要测试系统上的 Elixir 设置，请打开终端并在其中输入 iex。它将打开交互式 Elixir shell，如下所示 -

```
Erlang/OTP 19 [erts-8.0] [source-6dc93c1] [64-bit] 
[smp:4:4] [async-threads:10] [hipe] [kernel-poll:false]  

Interactive Elixir (1.3.1) - press Ctrl+C to exit (type h() ENTER for help) 
iex(1)>

```

Elixir 现在已在您的系统上成功设置。