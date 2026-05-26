# Jupyter QtConsole - 入门

在本章中，让我们了解如何开始使用 `QtConsole`。本章将向您概述该软件并解释其安装步骤。

## 概述

`Qt` 控制台是一个类似于 `IPython` 终端的 `GUI` 应用程序。但是，它提供了许多在基于文本的 `IPython` 终端中不可用的增强功能。增强功能包括内联数字、带语法突出显示的多行编辑、图形调用提示等。`Qt` 控制台可以使用任何 `Jupyter` 内核，默认为 `IPython` 内核。

## 安装

`Jupyter QtConsole` 是 `Jupyter` 项目的一部分。`Anaconda` 发行版中已经包含 `QTconsole` 应用程序。要单独安装它，请使用 `pip` 命令，如下所示 -

```
pip3 install qtconsole
```

您还可以使用 `conda` 命令来实现此目的 -

```
conda install qtconsole
```

您可以从 `Anaconda` 导航器启动 `Jupyter` 控制台。要从命令行启动它，您应该在 `Windows` 命令提示符或 `Anaconda` 提示符下使用以下命令 -

```
jupyter qtonsole
```

您将获得一个类似于 `IPython` 终端的终端，并带有第一个 `In[]` 提示符。您现在可以执行任何 `Python` 表达式，就像我们在 `IPython` 终端或 `Jupyter Notebook` 中所做的那样

![Jupyter QtConsole](img/e9d0a0a74415dce9a02fe00812e740c3.png)