# JOGL - 安装

本章介绍使用不同集成开发环境 (IDE) 在系统上设置使用 JOGL 的环境。

## 安装 JOGL

对于 JOGL 安装，您需要满足以下系统要求 -

### 系统要求

第一个要求是在您的计算机上安装 Java 开发工具包 (`JDK`)。

| 要求 | 描述 |
| --- | --- |
| `JDK`版本 | 1.4或以上 |
| 记忆 | 无最低要求 |
| 磁盘空间 | 无最低要求 |
| 操作系统 | 无最低要求 |

您需要按照给定的步骤设置环境才能开始 JOGL 应用程序开发 -

### 第 1 步 - 验证计算机上的 Java 安装

打开系统的控制台并执行以下 `java` 命令 -

| 平台 | 任务 | 命令 |
| --- | --- | --- |
| `Windows` | 打开命令控制台 | `C:\>java -version` |
| `Linux` | 打开命令终端 | `$ java -version` |
| `苹果` | 打开终端 | `机器：~ joseph$ java -version` |

验证相应操作系统上的输出。

| 平台 | 输出 |
| --- | --- |
| `Windows` | `java version "1.6.0_21"`<br>`Java(TM) SE Runtime Environment (build 1.6.0_21-b07)`<br>`Java HotSpot(TM) Client VM (build 17.0-b7, mixed mode, sharing)` |
| `Linux` | `java version "1.6.0_21"`<br>`Java(TM) SE Runtime Environment (build 1.6.0_21-b07)`<br>`Java HotSpot(TM) Client VM (build 17.0-b7, mixed mode, sharing)` |
| `苹果` | `java version "1.6.0_21"`<br>`Java(TM) SE Runtime Environment (build 1.6.0_21-b07)`<br>`Java HotSpot(TM) Client VM (build 17.0-b7, mixed mode, sharing)` |

### 第 2 步 – 设置 Java 开发工具包 (`JDK`)

如果您的计算机上未安装 `Java`，则需要从 `Oracle` 网站安装 `Java SDK`： [Oracle](http://www.oracle.com/technetwork/java/javase/downloads/index.html)。您可以从下载的文件中找到安装 `JDK` 的说明。您需要按照给定的说明来安装和配置设置。最后，设置 `PATH` 和 `JAVA_HOME` 环境变量以引用包含 `java.exe` 和 `javac.exe` 文件的目录，通常分别为 `java_install_dir/bin` 和 `java_install_dir`。

将`JAVA_HOME`环境变量设置为指向计算机上安装 `Java` 的同一路径上的基本目录位置。

| 平台 | 命令 |
| --- | --- |
| `Windows` | 设置环境变量`JAVA_HOME`为`C:\Program Files\Java\Jdk1.6.0_21` |
| `Linux` | `export JAVA_HOME=/usr/local/java-current` |
| `苹果` | `export JAVA_HOME=/Library/Java/Home` |

将 `Java` 编译器位置附加到系统路径，如下所示 -

| 平台 | 命令 |
| --- | --- |
| `Windows` | 在系统变量和`PATH`末尾追加字符串 `;%JAVA_HOME%\bin` |
| `Linux` | `export PATH=$PATH:$JAVA_HOME/bin/` |
| `苹果` | 不需要 |

### 第 3 步 – 下载 `JOGL`

*   您可以从网站[www.jogamp.org下载最新版本的 JOGL](http://jogamp.org/)
*   [前往www.jogamp.org](http://jogamp.org/)主页
*   单击“构建/下载”>“当前”(zip)。

![Jogamp主页](img/72ec1b62e693fecf331076ff151cb957.png)

这会将您带到网站维护的所有 API 的 `.jar` 文件列表。

![JAR 文件列表](img/d43a07a011392f8100a1db2ec07c80d5.png)

*   下载库 `.jar` 文件`jogamp-all-platforms.7z`、`OpenGL` 本机库`glugen-javadoc.7z`的 `java` 文档和 `JOGL` `jogl-javadocs.7z`。
*   使用任何 `zip` 解压软件解压下载的 `.jar` 文件。

当您打开解压的文件夹时，您将找到 `jar` 文件夹、源代码和其他文件。

![源代码文件夹](img/e4c6020e39dc6839f3a79b0b15c6fbbe.png)

获取支持IDE的源代码`gluegen-java-src.zip`和`jogl-java-src.zip`。这是可选的。

*   `jar`文件夹内有多个`.jar`文件。该文件集合属于 `Glugen` 和 `JOGL`。
*   `JOAMP` 提供支持各种操作系统（例如 `Windows`、`Solaris`、`Linux` 和 `Android`）的本机库。因此，您需要获取可以在您所需的平台上执行的适当的 `.jar` 文件。例如，如果您使用 `Windows 64` 位操作系统，则从 `jar` 文件夹中获取以下 `.jar` 文件 -
    *   `gluegenrt.jar`
    *   `jogl-all.jar`
    *   `gluegen-rt-natives-windows-amd64.jar`
    *   `jogl-all-natives-windows-amd64.jar`

![JAR 文件](img/b42ee852de4afeb8aa0a3c4119b32efa.png)

## 为 `Eclipse 4.4` 设置 `JOGL`

按照给定的程序设置 `JOGL` -

### 添加库

**步骤 1** - 打开 `Eclipse`。

**步骤 2** - 创建一个新项目。

**步骤 3** -在项目文件夹中创建一个名为`lib`的新文件夹。

**步骤 4** - 将文件`gluegen-rt-natives-windows-amd64.jar`、`gluegenrt.jar`、`jogl-all-natives-windows-amd64.jar`和`jogl-all.jar`复制到`lib`文件夹中。

![日食1](img/9f0f615ed5239a8c661645007f88247d.png)

**步骤 5** - 现在选择这些文件并右键单击鼠标按钮。将显示快捷菜单，其中包含“构建路径”>“添加到构建路径”。

![日蚀2](img/ed2e7e3bf15a0d741def7d0b6d594dce.png)

**步骤 6** - 要使所有 `.jar` 文件可供其他项目使用，请转到主菜单。选择“窗口”>“首选项”。出现“首选项”窗口。

![日食3](img/b3c55ce71591098891adb1fb6035a853.png) ![日食4](img/c3ae200b8fc835c7dbe24d3d1bc370ad.png)

*   在首选项窗口的左侧下拉菜单中，按照层次结构 - `Java` → 构建路径 → 用户库。
*   单击“新建...”按钮。
*   它会打开一个对话框。输入库名称 `jogl2.1`。
*   使用按钮“添加外部 JAR...”添加 jar 文件`gluegen-rt.jar`和`jogl-all.jar`。
*   它创建一个名为 `jogl2.1` 的新用户库。

同样的方式，我们可以为添加的`.jar`文件添加`java`文档和源代码。

### 添加本机库

**步骤 1** - 展开 `jogl-all.jar` 节点，选择 `Javadoc` 位置（无）。

**步骤 2** - 单击“新建...”按钮。输入 `JOGL` `Java` 文档的名称。

**步骤 3** - 单击“添加外部 JAR...”按钮。

**步骤 4** - 它会打开一个对话框，您需要在其中选择我们之前已经下载的 `JOGL` `Java` 文档的位置。

### 添加源代码

**步骤 1** - 选择节点本机库位置：（无）。

**步骤 2** - 单击“新建...”按钮。

**步骤 3** - 输入本机库的名称，然后单击“确定”按钮。

**步骤 4** - 单击“添加外部 JAR...”按钮。

**步骤 5** - 现在选择本机库文件（`gluegen-rt-natives-windows-amd64.jar` 和 `jogl-all-natives-windows-amd64.jar`）所在的路径。

**步骤 6** - 对源代码重复相同的过程。

**步骤 7** - 我们可以按照上面为本机库文件`gluegen-rt.jar`和`gluegen-rt-natives-windows-amd64.jar`给出的相同方式设置 `Javadoc`、源代码和 `.jar` 文件的位置。

## 为 `NetBeans 4.4` 设置 `JOGL`

让我们完成为 `NetBeans 4.4` 设置 `JOGL` 的步骤 -

### 添加库

**步骤 1** - 在主菜单中，选择“工具”>“库”。

![NetBeans1](img/5a6f0f77db8a4287ad8587d37ca89031.png)

**步骤 2** - 它会引导您进入`Ant Library Manager`。

![NetBeans2](img/3bcef6a51cf8a1c6d842a5343a841b0c.png)

**步骤 3** - 在“类路径”选项卡下，单击位于左下角的“新建库”按钮。它会打开一个小对话框。

**步骤 4** - 输入库名称`JoGL2.0`。

**步骤 5** - 单击“确定”按钮。

![NetBeans3](img/c5ae4bd54631c7a3a32d9dcce0298b4a.png)

**步骤 6** - 单击“添加 JAR/文件夹...”按钮。

**步骤 7** - 选择 `.jar` 文件`jogl-all.jar`和`gluegen-rt.jar`所在的路径。

要将 `JOGL` 库包含到每个项目中，请按照以下步骤操作 -

**步骤 1** - 右键单击项目名称。它显示一个快捷菜单。

![NetBeans4](img/16edd417bc5df0349cbc2e85588e5e8b.png)

**步骤 2** - 选择属性。它会打开一个名为“项目属性”的窗口。

![NetBeans7](img/287e69c42422cb549b58c690c1c7a086.png)

**步骤 3** -从左侧的类别中选择库。

**步骤 4** - 选择“编译”选项卡，然后单击“添加库...”按钮。出现添加库对话框。

**步骤 5** - 现在添加您之前创建的 `JOGL2.0` 库。

### 在每个项目中包含本机库

按照给定的步骤在每个项目中包含本机库 -

**步骤 1** - 右键单击该项目。

**步骤 2** - 选择设置配置 > 自定义...

![NetBeans8](img/543b61d09d141cb4bb5c344277877961.png)

它会引导您进入“项目属性”窗口。

![NetBeans9](img/128470b14da64f328ddd59a34522f5e0.png)

**步骤 3** - 在右侧的`VM`选项中，单击“自定义”按钮。

**步骤 4** - 浏览包含`JOGL`本机库`gluegen-rt-natives-windows-amd64.jar`和`jogl-all-natives-windows-amd64.jar`的路径。

### 添加本机库的 `Java` 文档

您需要再次打开 `Ant` 库管理器以使源代码和 `Javadoc` 可用于每个项目。按照给定的程序 -

**步骤 1** - 打开主菜单。

**步骤 2** - 选择工具 > 库。这将引导您到图书馆管理器。

**步骤 3** - 在`JavaDoc`选项卡下，单击“新建库...”按钮。

**步骤 4** - 输入`JOGLJavadoc`名称。（您可以输入任何想要的名称。）

**步骤 5** - 单击“添加罐子/库...”按钮。

**步骤 6** - 选择解压后的`JOGL`文档代码所在的路径。

### 添加原生库的源代码

**步骤 1** - 在“源”选项卡下，单击“新库...”按钮。输入`JOGL`源名称。

**步骤 2** - 单击“添加罐子/库...”按钮。选择解压后的源代码所在路径。

### 自定义 `JDK` 编辑器

**步骤 1** - 设置文件`jogl-all.jar`和`gluegen-rt.jar`的类路径。

**步骤 2** - 设置本机库`gluegen-rt-natives-windows-amd64.jar`和`jogl-all-natives-windows-amd64.jar`的路径，或从下载的文件夹中复制所有 `.jar` 文件并将其粘贴到`jse lib`文件夹中。