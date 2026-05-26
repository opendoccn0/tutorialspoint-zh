# Groovy - 环境

有多种方法可以设置 Groovy 环境。

## 二进制下载和安装

转至链接 [www.groovy-lang.org/download.html](http://www.groovy-lang.org/download.html) 以获取 Windows Installer 部分。单击此选项开始下载 Groovy 安装程序。

![Groovy 环境设置](img/4e2c7fe765cae7f86357f1f68878223b.png)

启动安装程序后，请按照以下步骤完成安装。

**步骤 1** - 选择语言安装程序。

![语言安装程序](img/002c0193d7adfca37283ae6faec2cf6e.png)

**步骤 2** - 单击下一个屏幕中的“下一步”按钮。

![Groovy 2.4.5 设置](img/b3371a61b14b084bbdd12d191cc77206.png)

**步骤 3** - 单击“我同意”按钮。

![许可协议](img/d700c173962663f7ec278b6a1f2815c3.png)

**步骤 4** - 接受默认组件并单击“下一步”按钮。

![选择组件](img/075d9feba8513b21611868a8d2c3ae0a.png)

**步骤 5** - 选择适当的目标文件夹，然后单击“下一步”按钮。

![安装位置](img/33a79a362fd57ec152730c87c0ed5ac7.png)

**步骤 6** - 单击“安装”按钮开始安装。

![开始菜单文件夹](img/716f19901d93014bae3b92a4640e451f.png)

**步骤 7** - 安装完成后，单击“下一步”按钮开始配置。

![安装完成](img/29bfebefc41195068366ccbe1e2d5f67.png)

**步骤 8** - 选择默认选项，然后单击“下一步”按钮。

![环境变量](img/6869e6c0641aba16b881cae8ec4b07da.png)

**步骤 9** - 接受默认文件关联并单击“下一步”按钮。

![文件关联](img/6fecb12494ee855aec5aca6c7f51ae6b.png)

**步骤 10** - 单击“完成”按钮完成安装。

![完成按钮](img/2ca152541732e42b7dcffd83dd1d397d.png)

完成上述步骤后，您就可以启动 `groovy shell`，它是 Groovy 安装的一部分，有助于测试 Groovy 语言的不同方面，而无需拥有成熟的 Groovy 集成开发环境。这可以通过从命令提示符运行命令 `groovysh` 来完成。

![运行命令 Groovysh](img/8edd129c33ddd2d0a0ae37fde8f0e16f.png)

如果您想将 `groovy` 二进制文件包含在 `Maven` 或 `gradle` 构建中，您可以添加以下行。

## Gradle

```
'org.codehaus.groovy:groovy:2.4.5'
```

## Maven

```
<groupId>org.codehaus.groovy</groupId>
<artifactId>groovy</artifactId>
<version>2.4.5</version>
```