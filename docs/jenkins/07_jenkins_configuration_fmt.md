# Jenkins - 配置

---

您可能在之前的练习中多次看到我们必须在 Jenkins 中配置选项。下面显示了 Jenkins 中的各种配置选项。

因此，人们可以通过单击左侧菜单侧的“管理 Jenkins”选项来获取 Jenkins 的各种配置选项。

![Jenkins配置1](img/1852bcd517528f503d1372ac9da2732e.png)

然后您将看到以下屏幕 -

![Jenkins配置2](img/0980054279e56b00f6bd8e64be49f9b8.png)

单击配置系统。下面讨论的是一些可以执行的 Jenkins 配置设置。

## Jenkins主目录

Jenkins 需要一些磁盘空间来执行构建和保存存档。人们可以从 Jenkins 的配置屏幕检查该位置。默认情况下，它设置为 `~/.jenkins`，并且该位置最初将存储在您的用户配置文件位置中。在适当的环境中，您需要将此位置更改为适当的位置来存储所有相关的构建和存档。一旦可以通过以下方式做到这一点

*   在启动 servlet 容器之前，将 `JENKINS_HOME` 环境变量设置为新的主目录。
*   将 `JENKINS_HOME` 系统属性设置为 servlet 容器。
*   将 JNDI 环境条目 `JENKINS_HOME` 设置为新目录。

以下示例将使用设置 `JENKINS_HOME` 环境变量的第一个选项。

首先新建一个文件夹 `E:\Apps\Jenkins`。将现有 `~/.jenkins` 中的所有内容复制到此新目录。

将 `JENKINS_HOME` 环境变量设置为指向计算机上安装 Java 的基本目录位置。例如，

| 操作系统 | 输出 |
| --- | --- |
| Windows | 将环境变量 `JENKINS_HOME` 设置为您想要的位置。例如，您可以将其设置为 `E:\Apps\Jenkins` |
| Linux | `export JENKINS_HOME=/usr/local/Jenkins` 或您想要的位置。 |

在 Jenkins 仪表板中，单击左侧菜单中的管理 Jenkins。然后单击右侧的“配置系统”。

在主目录中，您现在将看到已配置的新目录。

![Jenkins主目录](img/7b1e54ceb0b636173bc73a1ee87917ad.png)

## 执行者数量

这是指 Jenkins 机器上可以发生的并发作业执行总数。这可以根据要求进行更改。有时，建议将此数字保持与计算机上的 CPU 数量相同，以获得更好的性能。

## 环境变量

这用于添加将应用于所有作业的自定义环境变量。这些是键值对，可以在需要时在构建中访问和使用。

## Jenkins网址

默认情况下，Jenkins URL 指向 `localhost`。如果您的计算机设置了域名，请将其设置为域名，否则用计算机的 IP 覆盖 `localhost`。这将有助于设置从站以及使用电子邮件发送链接，因为您可以使用环境变量 `JENKINS_URL`（可以通过 `${JENKINS_URL}` 访问）直接访问 Jenkins URL。

## 电子邮件通知

在电子邮件通知区域中，您可以配置发送电子邮件的 `SMTP` 设置。这是 Jenkins 连接到 `SMTP` 邮件服务器并向收件人列表发送电子邮件所必需的。