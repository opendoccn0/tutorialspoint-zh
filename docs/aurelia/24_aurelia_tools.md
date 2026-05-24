# Aurelia - 工具

* * *

在本章中，您将学习如何设置和使用**aurelia-tools**。

## 第 1 步 - 根文件夹

让我们创建一个根文件夹，用于保存所有 Aurelia 应用程序。

```
C:\Users\username\Desktop>mkdir aurelia-projects

```

## 第 2 步 - Aurelia 工具

在**aurelia-projects**文件夹中，我们将从 github 克隆**aurelia-tools**存储库。

```
C:\Users\username\Desktop\aurelia-projects>git clone https://github.com/aurelia/tools.git

```

## 第 3 步 - 创建一个新项目

要启动一个新的 Aurelia 项目，推荐的方法是使用**aurelia-sculpts**之一。让我们从 git 克隆 Aurelia 骨架。

```
C:\Users\username\Desktop\aurelia-projects>git clone https://github.com/aurelia/skeleton-navigation.git

```

我们还需要安装包、模块和依赖项。您可以在各种骨架应用程序之间进行选择。我们将使用**Skeleton-es2016**。

```
C:\Users\username\Desktop\aurelia-projects\skeleton-navigation\skeleton-es2016>npm install
C:\Users\username\Desktop\aurelia-projects\skeleton-navigation\skeleton-es2016>jspm install

```

最后，我们需要运行以下代码来搭建开发环境。

```
C:\Users\username\Desktop\aurelia-projects\skeleton-navigation\skeleton-es2016>gulp build-dev-env

```

## 第 4 步 - 更新

使用以下命令更新本地存储库。

```
C:\Users\username\Desktop\aurelia-projects\skeleton-navigation\skeleton-es2016>gulp update-own-deps

```

## 第 5 步 - 拉动

我们还可以在不构建的情况下拉取 Aurelia 依赖。

```
C:\Users\username\Desktop\aurelia-projects\skeleton-navigation\skeleton-es2016>gulp pull-dev-env

```