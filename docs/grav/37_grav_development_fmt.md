# 重力 - 发展

您可以使用不同类型的开发来构建 Grav，例如 `Grav Core`、`Grav Plugins`、`Grav Skeleton` 和 `Grav Themes`。

## 重力核心

Grav 是一种现代 CMS，其中编写内容非常简单，构建页面也更加友好和直观。Grav 核心特别谈到系统文件夹，它控制着 Grav 的一切，代表着 Grav 工作流程和生命周期的品质。它主要关注可以很好地编写的页面。它专注于您的内容并将您的内容转变为可导航的网站。

## 重力插件

插件是一款提供增强功能的软件，而这些功能最初不是由 Grav 的核心功能完成的。Grav 存储库上有许多可用的插件，这些插件显示了该网站的功能。

考虑以下与 Grav 插件相关的几点 -

*   Grav 本身是超级精简的，它只为您的网站添加所需的插件。
*   无需等待添加您想要的额外功能。要实现这一点，只需创建一个插件来扩展 Grav。
*   插件非常灵活和强大，可以显示站点地图、博客档案、搜索引擎、提供面包屑等。

## 重力骷髅

Grav 框架描述了一个示例站点，其中包含 Grav 核心、插件、页面、主题。Grav 背后的最初想法是非常轻松地构建网站。开发站点所需的所有内容都放在 `user` 文件夹中。Grav 的骨架带有插件、主题等各种依赖项，并存储在可解压的包中。

## 重力主题

Grav 支持不同类型的主题，这些主题构成 Grav 网站的组成部分。当您在系统上安装 Grav 时，它会附带 `Antimatter` 主题。大多数主题都带有骨架包或示例页面。您可以在 `user/pages` 文件夹下看到示例页面，它提供与骨架包类似的体验。

安装的主题需要适合您的页面的树枝模板。主题是主题和内容的结合，相当于整个网站的设计。您可以根据您的设计创建自己的树枝模板引擎。

## 主题/插件发布流程

您可以注意到 Grav 存储库中添加的您创建的主题或插件的一些要点。

*   它是一个由麻省理工学院授权的开源软件。
*   它有 `README.md` 文件，指定项目的安装过程和配置。
*   它包含 `blueprints.yaml` 文件，其中包含有关资源的信息，可以在每个插件和主题的根目录中找到。
*   包含 `CHANGELOG.md` 文件，其中包含主题或插件的版本，并在文件发生更改时显示信息。
*   创建发布版本是将您完成的主题或插件放置在 `GitHub` 上的更好方式。如果没有发布版本，那么您将找不到您的插件或主题。
*   添加有关您的插件或主题的详细信息，并进行测试以确保其工作功能。

### ChangeLog Format

`changelog format` 是用 Markdown 语法编写的，它将内容和视觉显示分开。它使用简单的 CSS，格式如下。

```
# vX.Y.Z
## 01/01/2015
1\. [](#new)
   * New features added
   * Another new feature
2\. [](#improved)
   * Improvement made
   * Another improvement
3\. [](#bugfix)
   * Bugfix implemented
   * Another bugfix
...repeat...
```

### GitHub Setup

`GitHub` 是最大的开放社区，您可以与用户分享您的项目，获取反馈并对托管在 GitHub 上的存储库做出贡献。

将外部存储库的 URL 克隆到本地系统上的单个项目文件夹中。您可以将外部 Git 存储库克隆到新的存储库，如下所示。

打开命令行并创建一个名为 `"my_project"` 的文件夹。

```
$ mkdir my_project
$ cd my_project
$ mkdir Grav
$ cd Grav
$ git clone https://github.com/getGrav/Grav.git
$ git clone https://github.com/Grav_project/Grav-plugin-error.git
$ git clone https://github.com/ Grav_project /Grav-plugin-problems.git
$ git clone https://github.com/ Grav_project /Grav-theme-antimatter.git
```

这里 `Grav_project` 是一个存储库，您将从中获取所有文件和文件夹，这些内容将保存在 `/my_project/Grav` 文件夹中。Grav 包含依赖项，例如 `error` 插件、`problems` 插件和 `Antimatter` 主题。

您可以使用 `bin/Grav new-project` 命令为 Grav 设置测试站点。我们需要从 web 根目录开发克隆的代码。因此，我们必须使用 `-s` 标志将相关部分符号链接到 `bin/Grav new-project` 命令。

在名为 `.Grav/` 的新文件夹中创建一个配置文件，以通过命令查找存储库，您需要在根目录下创建此文件。

```
$ cd
$ mkdir .Grav
$ vi .Grav/config
```

导航到您的 Grav 文件夹，并使用 `-s` 标志设置符号链接的站点。

```
$ cd ~/Projects/Grav/Grav
$ bin/Grav my-project -s ~/www/Grav
```

这里，`www` 是根文件夹，`Grav` 是您将要创建测试站点的位置。

![Grav Development](img/5e7afe136591b57e0896224ec4a91e58.png)