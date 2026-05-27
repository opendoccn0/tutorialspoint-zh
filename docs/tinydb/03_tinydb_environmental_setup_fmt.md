# TinyDB - 环境设置

---

## TinyDB 设置的先决条件

要安装 TinyDB，您的系统中必须安装 Python 3.6 或更高版本。您可以访问链接 [www.python.org](https://www.python.org/downloads/) 并选择适合您操作系统的最新版本，即 Windows 和 Linux/Unix。我们有一个关于 Python 的综合教程，您可以在 [www.tutorialspoint.com上参考](https://www.tutorialspoint.com/python3/index.htm)

## 安装TinyDB

您可以通过三种不同的方式安装 TinyDB：使用包管理器、从其源代码或从 GitHub。

### 使用包管理器

TinyDB 的最新发行版本可通过包管理器 `pip` 和 `conda` 获得。让我们检查一下如何使用它们来安装 TinyDB -

要使用 `pip` 安装 TinyDB，您可以使用以下命令 -

```
pip install tinydb
```

要通过 `conda-forge` 安装 TinyDB，您可以使用以下命令 -

```
conda install -c conda-forge tinydb
```

### 从源头

您还可以从源代码分发安装 TinyDB。转到链接 [https://pypi.org/project/tinydb/#files](https://pypi.org/project/tinydb/#files) 下载文件并从源代码构建它。

### 来自 GitHub

要使用 GitHub 安装 TinyDB，请获取最新的开发版本，解压文件，然后使用以下命令进行安装 -

```
pip install
```

## 设置 TinyDB

安装后，请使用以下步骤设置 TinyDB 数据库。

### 第 1 步：导入 TinyDB 及其查询

首先，我们需要导入 `TinyDB` 及其 `Query`。使用以下命令 -

```
from tinydb import TinyDB, Query
```

### 第 2 步：创建文件

`TinyDB` 数据库可以存储多种格式的数据，例如 XML、JSON 等。我们将使用以下文件创建一个 JSON 文件 -

```
db = TinyDB('Leekha.json')
```

上面的命令将创建 `TinyDB` 类的实例并将文件 `Leekha.json` 传递给它。这是我们的数据将被存储的文件。现在，`TinyDB` 数据库设置已准备就绪，您可以对其进行操作。现在我们可以插入数据并操作数据库中的值。

## 卸载TinyDB

如果您需要卸载 TinyDB，可以使用以下命令 -

```
pip uninstall tinydb
```