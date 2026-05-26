# 机器人框架 - Unix 和 Linux 安装

现在让我们看看在 Unix/Linux 机器上安装 Python 的几个简单步骤。打开 Web 浏览器并转到[https://www.python.org/downloads/](https://www.python.org/downloads/)。

*   点击链接下载适用于 Unix/Linux 的压缩源代码。
*   下载并解压文件。
*   如果您想自定义某些选项，请编辑`module/Setup`文件。
*   运行`./configure`脚本
*   `make`
*   进行`make install`

这会将 Python 安装在标准位置`/usr/local/bin`并将其库安装在`/usr/local/lib/pythonXX`处，其中 XX 是 Python 的版本。

## 在 Unix/Linux 下设置路径

将 Python 目录添加到 Unix 中特定会话的路径 -

### 在 csh shell 中

输入`setenv PATH "$PATH:/usr/local/bin/python"`并按 Enter。

### 在 bash shell 中 (Linux)

输入`export PATH="$PATH:/usr/local/bin/python"`并按 Enter。

### 在 sh 或 ksh shell 中

输入`PATH="$PATH:/usr/local/bin/python"`并按 Enter。

**注意** - `/usr/local/bin/python`是 Python 目录的路径

## 安装 pip

现在，我们将检查下一步，即 python 的 pip 安装。PIP 是一个用于安装 python 模块的包管理器。

PIP 与 python 一起安装，您可以在命令行中检查相同的内容，如下所示 -

### 命令

```
pip --version
```

![安装画中画](img/875b8aa557955370eb3d641dea5a3159.png)

在这里我们仍然没有得到 pip 的版本。我们需要将 pip 路径添加到环境变量中，以便我们可以全局使用它。PIP 将安装在 python 的 Scripts 文件夹中，如下所示 -

![安装的脚本](img/071724f7e6c91290055277a6f90200f0.png)

返回环境变量并将 pip 的路径添加到变量列表中。将`C:\Python27\Scripts`添加到环境变量中，如下所示 -

![环境变量Ex](img/cb6c64befd2c5b3d71a7b15941343b03.png)

现在打开命令行并检查安装的 pip 版本 -

![命令行](img/a31e3e035d98ad54b1d3d8dd077b0242.png)

现在，我们已经安装了 python 和 pip。

## 安装机器人框架

我们现在将使用`pip` – python 包管理器来安装机器人框架，其命令如下 -

### 命令

```
pip install robotframework
```

![安装机器人框架](img/d5c08dbb14004dd33336e24a67d01734.png)

安装完成后，您可以检查安装的机器人框架的版本，如下所示 -

### 命令

```
robot --version
```

![框架已安装](img/119abdc86f8768abf12bcd572ad77985.png)

所以，我们可以看到Robot Framework 3.0.4已安装。

## 安装 wxPython

我们需要`wxPython` for Robot Framework RIDE，它是 Robot Framework 的 IDE。

**对于 Windows 来说**，要获取`wxPython`所需的下载，请访问以下 URL -

[https://sourceforge.net/projects/wxpython/files/wxPython/2.8.12.1/](https://sourceforge.net/projects/wxpython/files/wxPython/2.8.12.1/)

并且，根据您的 Windows 操作系统下载适用于 Windows 的 32 位或 64 位`wxpython`。

![安装 wxPython](img/1d9b5977903e7c7c65d5f13ee8d825b5.png)

下载 32 位`wxPython`并安装它。

![位 wxPython](img/7901068db8b0ffce7dce78e5bb0b1def.png)

安装完成后，它会打开命令行并自动运行一些命令，如下所示 -

![位wxPython Ex](img/cc35251d874093029e3bb9c2881a292b.png)

`wxPython`现已安装。RIDE IDE 需要此模块才能用于下一步的 Robot Framework。

**在 Linux 上**，您应该能够使用包管理器安装`wxPython`。例如，在基于 Debian 的系统（例如 Ubuntu）上运行`sudo apt-get install python-wxgtk2.8`应该就足够了。

在 OS X 上，您应该使用从`wxPython`下载页面找到的`wxPython`二进制文件。`wxPython2.8`仅提供 32 位版本，因此 Python 也必须在 32 位模式下运行。这可以通过运行全局来完成

```
defaults write com.apple.versioner.python Prefer-32-Bit -bool yes
```

或者，仅用于 RIDE 执行 -

```
VERSIONER_PYTHON_PREFER_32_BIT=yes ride.py
```

## 安装 RIDE

RIDE 是机器人框架 IDE。我们可以使用`pip`来安装它，如下所示。

### 命令

```
pip install robotframework-ride
```

![安装骑行](img/b5b02fce0307974ddd5085b73bce916b.png)

安装完成后，打开命令提示符并键入以下命令以打开 RIDE-IDE。

### 命令

```
ride.py
```

上述命令打开 IDE，如下所示 -

![骑乘IDE](img/e89df414c13b053a05d754d6bda51f03.png)

这样我们就完成了 Robot Framework 的安装，可以开始使用它了。

## 结论

我们现在知道如何安装 python、pip、机器人框架，并安装 RIDE 以使用机器人框架中的测试用例。