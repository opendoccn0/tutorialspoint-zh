# Jenkins – Maven 设置

* * *

## 第 1 步：下载并设置 Maven

maven 的官方网站是[Apache Maven](https://maven.apache.org/download.cgi)。如果你点击给定的链接，你可以得到maven官方网站的主页，如下所示。

![Maven 设置](img/726da36df1cd6d54e1478b2f881e3af0.png)

浏览该站点时，转到“文件”部分并下载 Binary.zip 文件的链接。

![Maven下载](img/c7f12e090e3b6fc9688942b1e2285e7d.png)

下载文件后，将文件解压到相关的应用程序文件夹。为此，maven 文件将放置在 E:\Apps\apache-maven-3.3.3 中。

## 第 2 步：设置 Jenkins 和 Maven

在 Jenkins 仪表板（主屏幕）中，单击左侧菜单中的管理 Jenkins。

![设置 Maven Jenkins](img/9b315d7cf63294ca0e27ed5f0141dd6c.png)

然后，单击右侧的“配置系统”。

![管理Jenkins1](img/74ad01ee6419c0fae2253671e72e2e1d.png) ![管理 Jenkins2](img/d2772e4a2236b0400830722802560397.png)

在配置系统屏幕中，向下滚动直到看到 Maven 部分，然后单击“添加 Maven”按钮。

![添加Maven](img/50ea338a31e0e43344ff22fe26372727.png)

取消选中“自动安装”选项。

添加设置的任何名称和 MAVEN_HOME 的位置。

然后，单击屏幕末尾的“保存”按钮。

![配置Maven](img/ac0012f25e980adde14702b6a4fe013c.png)

您现在可以使用“Maven 项目”选项创建作业。在 Jenkins 仪表板中，单击“新建项目”选项。

![Jenkins仪表板1](img/70443082cac9656942f91c14aa70931c.png) ![Jenkins仪表板2](img/b2b68174d8f3feadabcb65e67d3098dd.png)