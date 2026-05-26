# 烧瓶 – 环境

## 先决条件

安装 Flask 通常需要 Python 2.6 或更高版本。尽管 Flask 及其依赖项可以很好地与 Python 3（Python 3.3 及以上版本）配合使用，但许多 Flask 扩展无法正确支持它。因此，建议在Python 2.7上安装Flask。

## 安装virtualenv作为开发环境

`virtualenv`是一个虚拟 Python 环境构建器。它可以帮助用户并行创建多个 Python 环境。从而可以避免不同版本库之间的兼容性问题。

### 安装virtualenv

以下命令安装`virtualenv`：

```
pip install virtualenv
```

该命令需要管理员权限。在 Linux/Mac OS 上，在`pip`之前添加`sudo`。如果您使用的是 Windows，请以管理员身份登录。在 Ubuntu 上，`virtualenv`可以使用其包管理器进行安装。

```
sudo apt-get install virtualenv
```

### 创建虚拟环境

安装后，将在文件夹中创建新的虚拟环境。

```
mkdir newproj
cd newproj
virtualenv venv
```

### 激活虚拟环境

要激活相应的环境，在**Linux/OS X**上，使用以下命令：

```
venv/bin/activate
```

在**Windows**上，可以使用以下内容：

```
venv\scripts\activate
```

### 在虚拟环境中安装Flask

我们现在准备在这个环境中安装 Flask。

```
pip install Flask
```

上述命令可以直接运行，无需虚拟环境进行系统范围的安装。