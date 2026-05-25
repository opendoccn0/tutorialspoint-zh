# Behave - 报告

报告生成是实现测试自动化框架最重要的步骤之一。执行结束时，我们不能依赖控制台输出，而应该有详细的报告。

它应该包含有关通过、失败、跳过的测试计数、功能和场景细分的信息。Behave 不会生成内置报告，但它可以以多种格式输出，我们可以利用第三方工具来生成报告。

Behave 中所有可用的格式化程序均通过以下命令显示：

```bash
behave --format help
```

当您使用该命令时，您的计算机上将出现以下屏幕：

![报告](img/f3cb1b8637d7cd4bb9cc1fa42836104e.png)

一些常见的 Behave 报告是：

*   Allure 报告。
*   输出 JSON 报告。
*   JUnit 报告。

## JUnit 报告

让我们执行一个具有两个功能文件的测试，测试结果如下：

![JUnit 报告](img/32449e1f0b5fae078f6eaf4ab64ab7ca.png)

上述测试的项目文件夹结构如下：

![项目文件夹结构](img/8f4420aba5783eb77309e946b9537d0b.png)

### 步骤 1 - 执行命令

要创建 JUnit 报告，请运行下面给出的命令：

```bash
behave --junit
```

### 步骤 2 - 报告文件夹生成

项目内生成一个称为 `reports` 的文件夹，名称为 `TESTS-<feature file name>.xml`。

![报告文件夹生成](img/4f68b9ee925c9beebf9f0d6c04e2cf0d.png)

这里，`Payment` 和 `Payment1` 是特征文件的名称。

### 步骤 3 - 生成报告到特定文件夹

要将报告生成到特定文件夹，例如 `my_reports`，我们必须运行下面提到的命令：

```bash
behave --junit --junit-directory my_reports
```

![特定文件夹](img/eb721e5f06108612bea065da907c262e.png)

项目中会生成一个名为 `my_reports` 的文件夹，其中包含报告。

## JSON 报告

我们可以创建 Behave JSON 报告。JSON 实际上是一个格式化程序。

让我们执行一个具有两个功能文件的测试，测试结果如下：

![功能已通过](img/4dd5e51974ab6134e26a954ea15ff661.png)

上述测试的项目文件夹结构如下：

![结构](img/958c20bca5c482fc8144540a6522ea93.png)

### 步骤 1 - 执行命令

要在控制台中创建 JSON 输出，请运行命令：

```bash
behave -f json
```

将出现以下屏幕：

![控制台输出](img/09f403a2f8c9a78c8629e108aef53abd.png)

### 步骤 2 - 以可读格式输出

要以更易读的格式创建 JSON 输出，请运行以下命令：

```bash
behave -f json.pretty
```

下图中捕获的输出的某些部分：

![JSON pretty](img/2ac01d75bcc981763b814422b2df1481.png)

### 步骤 3 - 生成报告到特定文件夹

要将报告生成到特定文件夹（例如 `my_reports.json`），我们必须运行以下命令：

```bash
behave –f json.pretty –o my_reports.json
```

下图代表计算机上将出现的屏幕。

![我的报告 Json](img/c8e88257306ec43e5136e2f83b2eeca0.png)

项目中会生成一个名为 `my_reports.json` 的文件，其中包含所执行的所有功能的详细信息。

## Allure 报告

要在 Behave 中生成 Allure 报告，首先我们必须在系统中安装 Allure。

### 安装 Allure

要在 Linux 中从命令行安装，请依次运行以下命令：

```bash
sudo apt-add-repository ppa:qameta/allure
sudo apt-get update
sudo apt-get install allure
```

对于 Mac 用户，安装是通过 Homebrew 使用以下命令完成的：

```bash
brew install allure
```

对于 Windows，Allure 是从 Scoop 安装程序安装的。运行以下命令下载并安装 Scoop，最后在 PowerShell 中执行它：

```powershell
scoop install allure
```

要从 Scoop 更新 Allure 发行版安装，请从 Scoop 的安装目录运行以下命令：

```powershell
\bin\checkver.ps1 allure -u
```

最后，运行下面给出的命令：

```powershell
scoop update allure
```

### 安装 Allure-Behave 插件

安装 Allure 后，我们必须获取 Python 的 Allure-Behave 集成插件。为此，请运行以下命令：

```bash
pip install allure-behave
```

要验证 Allure 是否已成功安装，请运行以下命令：

```bash
allure
```

### 生成报告

让我们执行一个具有两个功能文件的测试，测试结果如下：

![执行测试](img/7850931d2e0e79c0467228423c409f23.png)

上述测试的项目文件夹结构如下：

![我的 Allure](img/d7121d1030813964f74b67980a8868cb.png)

#### 步骤 1 - 生成报告到特定文件夹

要将报告生成到特定文件夹（例如 `my_allure`），我们必须运行以下命令：

```bash
behave -f allure_behave.formatter:AllureFormatter –o my_allure
```

您将看到如下所示的屏幕：

![JSON 扩展](img/193648cb4fe9aeaa68b8309ad66a0775.png)

项目中会生成一个名为 `my_allure` 的文件夹，其中包含扩展名为 `.json` 的文件。

#### 步骤 2 - 启动网络服务器

要启动 Web 服务器，请运行下面给出的命令：

```bash
allure serve my_allure
```

这里，`my_allure` 是包含 Allure JSON 文件的目录。

![Allure JSON 文件](img/57c888d87d918c64203d0995323a46e2.png)

同时，浏览器打开，Allure 报告如下所示：

![Allure 报告](img/448af4bfa698bae6d0cc32bd0c889268.png)

我们还可以单击各个功能并查找其细分，如下所示：

![Allure 功能详情](img/d7e747979ef527e7e8828be2426c60a8.png)
![Behave 功能详情](img/eca9e35c97a429e357eac0631fc5e058.png)