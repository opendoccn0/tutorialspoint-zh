# 在 Python 中生成 HTML 测试报告

我们可以使用 Pytest 测试框架通过 Selenium 测试生成 HTML 报告。要配置 Pytest，我们必须运行以下命令：

```
pip install pytest
```

安装完成后，我们可以运行命令来检查安装的 Pytest 版本：

```
pytest –version
```

作为 Pytest 标准，包含 Pytest 的 Python 文件应以 `test_` 开头或以 `_test` 结尾。此外，所有测试步骤都应位于名称以 `test_` 开头的方法中。

要运行 Pytest 文件，我们可以打开终端并从当前目录移动到我们要执行的 Pytest 文件的目录。然后，运行下面提到的命令：

```
py.test -v -s
```

让我们看一下遵循 Pytest 测试框架的项目结构。

![Pytest 测试框架](img/d945d4847c3153b5a18c0b2554f15ad5.png)

在上图中，它显示 Pytest 文件的名称为 `test_p.py`，并且包含一个名为 `test_SeleniumTest` 的测试方法。

要为 Selenium 测试生成 HTML 报告，我们必须使用以下命令安装一个插件：`pip install pytest-html`。要生成报告，我们必须从当前目录移动到要执行的 Pytest 文件的目录。然后运行命令：`pytest --html=report.html`。

成功执行此命令后，项目中会生成一个名为 `report.html` 的新文件。

![Python项目测试](img/a25e6986ae24aaf018d982f4bb8cc080.png)

右键单击 `report.html` 并选择“复制路径”选项。

![报告 HTML](img/5809396e6cab4c9d336a460243120a56.png)

在浏览器中打开复制的文件路径，即可获取 HTML 报告。

![报告](img/9216b7b4eabacd1765b072ed108d2b99.png)

HTML 报告提供了执行测试的环境的信息。它还包含有关测试摘要和结果的信息。