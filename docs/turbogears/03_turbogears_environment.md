# TurboGears - 环境

* * *

## 先决条件

Python 2.6 或更高版本。TurboGears 的早期版本不兼容 Python 3.X。最新版本声称在 Python 3.X 上运行良好。不过TurboGears的官方文档仍然基于Python 2.7环境。

以下命令**安装 virtualenv** -

```
pip install virtualenv

```

该命令需要**管理员**权限。在 Linux/Mac OS 上，**在 pip 之前**添加sudo。如果您使用的是 Windows，请以管理员身份登录。在 Ubuntu 上，virtualenv 可以使用其包管理器进行安装。

```
Sudo apt-get install virtualenv

```

安装后，将在文件夹中创建新的虚拟环境。

```
mkdir newproj
cd newproj
virtualenv venv

```

激活相应的环境，在**Linux/OS X上**

```
venv/bin/activate

```

**在Windows**上

 **```
venv\scripts\activate

```

我们现在已准备好在此环境中**安装 TurboGears 。**TurboGears 的最小安装是通过以下命令完成的 -

```
pip install TurboGears2

```

上述命令可以直接运行，无需虚拟环境进行系统范围的安装。

要安装 TurboGears 以及开发工具，请使用以下命令 -

```
pip install tg.devtools

```**