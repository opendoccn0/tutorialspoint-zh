# Behave - 安装

* * *

Behave安装可以通过以下方式完成 -

### 带点

对于 Behave 安装，我们应该在系统中安装**pip——Python 语言的软件包安装程序。**如果Python版本大于2（最高2.7.9），则默认安装pip。

要安装 pip，请运行下面提到的命令 -

```
pip install pip

```

**要使用Behave**安装 pip ，请运行下面给出的命令 -

```
pip install behave

```

您的计算机上将出现以下屏幕 -

![Behave安装](img/4931ba17175660afc53fc168e1bcbb18.png)

我们可以使用以下命令更新 Behave 的现有版本 -

```
pip install –U behave

```

我们还可以使用**easy_install**进行 Behave 安装。

要安装安装工具，请运行下面提到的命令 -

```
pip install setuptools

```

现在，对于 Behave 安装，请运行以下命令：

```
easy_install behave

```

我们可以使用下面给出的命令更新现有版本的Behave：

```
easy_install –U behave

```

### 与源分布

解压 Behave 源代码发行版后，输入新生成的目录**“behave-<version>”**并执行下面提到的命令 -

```
python setup.py install

```

### 使用 Git 存储库

我们首先应该在系统中安装 pip。

稍后，要安装最新版本的 Behave with Git 存储库，请运行下面提到的命令 -

```
pip install git+https://github.com/behave/behave

```

如果我们使用**PyCharm 编辑器**编写 Behave 代码，我们应该安装 PyCharm 的专业版以及与其一起安装的 Gherkin 插件。