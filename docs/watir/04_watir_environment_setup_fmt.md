# Watir - 环境设置

***

要使用 Watir，我们需要安装以下内容 -

*   安装 Ruby
*   安装 Watir
*   Ruby矿 (IDE)

由于 Watir 是使用 Ruby 构建的，因此我们需要安装 Ruby 和 gem（Ruby 的包管理器）。

## Windows 上的 Ruby 安装

要在 Windows 上安装 Ruby，请访问 - [https://rubyinstaller.org/downloads/](https://rubyinstaller.org/downloads/)

![Ruby安装](img/5cedff13f33bace9050b5fc3d89fadcf.png)

根据您的 32 位或 64 位操作系统安装 `ruby​​` 版本。在这里，我们安装了突出显示的一个，如屏幕截图所示。下载后，按照提示步骤进行安装。

安装完成后，通过检查命令行中的版本来检查 `ruby​​` 是否已安装，如下所示 -

```
C:\> ruby -v
```

如果 Ruby 安装成功，您可以看到如下所示的输出 -

![Ruby已安装](img/c9b5a19a53226ad4a4c1a475d7f1dac6.png)

安装的版本是 2.6.3。我们已经在我们的系统上成功安装了 Ruby。随着 Ruby 安装，`gem` 也安装了 `ruby​​` 包管理器。您可以检查安装的 `gem` 版本，如下所示 -

![Ruby包管理器](img/6dd230c40c5b5661ae6e5d7b45412f36.png)

我们已经完成了 Windows 上 Ruby 和 Gem 的安装。

## Linux 上的 Ruby 安装

要在 Linux 上安装 Ruby，请在 Linux 终端中运行以下命令 -

```
wget -O ruby-install-0.6.0.tar.gz https://github.com/postmodern/ruby-install/archive/v0.6.0.tar.gz
tar -xzvf ruby-install-0.6.0.tar.gz
cd ruby-install-0.6.0/
sudo make install
ruby-install ruby 2.5.3
```

## Mac 上的 Ruby 安装

要在 Linux 上安装 Ruby，请在 Mac 终端中运行以下命令 -

### 安装xcode

```
xcode-select --install
```

### 安装 HomeBrew

```
/usr/bin/ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```

### 安装rbenv

```
brew install rbenv
rbenv init
touch ~/.bash_profile
echo 'eval "$(rbenv init -)"' >> ~/.bash_profile
source ~/.bash_profile
rbenv install 2.5.3
rbenv local 2.5.3
```

### 安装 Watir

安装 `watir` 的命令是 -

```
gem install watir
```

宝石安装 watir

然后您可以观察输出屏幕，如下所示 -

![安装 Watir](img/6d0cf282157f180f594c5a8d161186ea.png)

## RubyMine IDE

我们将使用 RubyMine IDE 来编写和执行我们的测试用例。RubyMine IDE 的官方网站是 [www.jetbrains.com/ruby](https://www.jetbrains.com/ruby/)。

![RubyMine IDE](img/cfdce8a9bb7ca15e4f454192215455ab.png)

RubyMine 是一款付费 IDE，可免费试用 30 天。单击免费试用按钮进行下载。您还可以使用您选择的其他 IDE 来编写测试用例。

单击免费试用按钮，它将开始下载。下载完成后，将其安装到您的系统上。

![RubyMine 设置](img/38770cdabfae67f7ecbac9288ace9ff0.png)

单击下一步并继续安装。安装完成后，打开 IDE，它会要求您创建项目，如下所示 -

![RubyMine 已安装](img/6598ef22f4d9d7c1be15f702eac7c5c6.png)

单击“创建新项目”，我们输入了项目名称 `Watir`，这是 IDE 中的显示 -

![新项目](img/c7b1b641ce9e31d37134d1e6c7f474a1.png)

我们将在 `watir/` 文件夹中编写测试用例并执行它。