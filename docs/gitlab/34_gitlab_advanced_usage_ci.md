# GitLab CI - CI 的高级用法

* * *

## 环境和部署

环境用于测试、构建和部署 CI（持续集成）作业，并通过 GitLab 控制软件的持续部署。GitLab CI 能够跟踪您的项目部署，您也将了解服务器上正在部署的内容。

环境的名称可以使用*环境：名称*字符串来定义，并包含以下内容 -

*   字母
*   数字
*   空间
*   -
*   _
*   /
*   $
*   {
*   }

## 将 SSH 密钥与 GitLab CI/CD 结合使用

您可以设置 SSH（Secure Shell 或 Secure Socket Shell）密钥以在计算机和 GitLab 之间提供可靠的连接。SSH 密钥可以在以下情况下与 GitLab CI/CD 一起使用：

*   您需要检查内部子模块。
*   您需要使用包管理器下载私有包。
*   您需要将应用程序安装到您自己的服务器上。
*   您从构建环境向远程服务器执行 SSH 命令。
*   您需要将文件从构建环境 rsync 到远程服务器。

GitLab SSH 密钥设置章节中解释了[SSH 密钥设置](/gitlab/gitlab_ssh_key_setup.htm)。

## 文物

工件用于在成功后将文件和目录列表附加到作业。工件包含以下类型 -

*   **artifacts:name** - 该指令用于指定创建的工件存档的名称。它为创建的工件存档提供唯一的名称，这在您从 GitLab 下载存档时很有帮助。
*   **artifacts:when** - 该指令用于在作业失败时上传工件。它包含以下值：
    *   **on_success** - 用于在作业成功时上传工件。
    *   **on_failure** - 用于在作业失败时上传工件。
    *   **总是**- 它用于上传工件，无论作业状态如何。
*   **artifacts:expire_in** - 它定义工件在过期并因此被删除之前应存活多长时间，因为它们上传并存储在 GitLab 上

## 触发管道

触发器可以强制通过 API 调用重建特定分支或标签，并且具有*旧*标签的触发器将有权访问当前项目。

可以按照以下步骤添加新触发器 -

**第 1 步**- 登录您的 GitLab 帐户并转到您的项目 -

![GitLab CI 的使用](img/39828c64e14b75207a84122a383eb335.png)

**步骤 2** - 单击*“设置”*选项卡下的*CI/CD*选项，然后展开*“管道触发器”*选项 -

**![GitLab CI 的使用](img/ea58a11242d1e704a93b4d435f056ea0.png)

输入触发器的描述，然后单击*“添加触发器”*按钮。

**步骤 3** - 接下来，创建触发器后将显示成功消息 -

![GitLab CI 的使用](img/43c1e31be23011f6996a4689eb9bb0c3.png)

**步骤 4** - 现在转到*“设置”选项卡下的**CI/CD*选项，然后展开*“管道触发器”*选项。您将看到新创建的触发器以及令牌，如下图所示 -

**![GitLab CI 的使用](img/64f2ed7e891e628d64d26aac470a4106.png)

## 管道时间表

您可以使用管道计划以特定时间间隔运行管道。要创建管道计划，请使用以下步骤 -

**第 1 步**- 登录您的 GitLab 帐户并转到您的项目 -

![GitLab CI 的使用](img/39828c64e14b75207a84122a383eb335.png)

**步骤 2** - 单击*CI/CD*选项卡下的*Schedules*选项，然后单击*New Schedule*按钮 -

**![GitLab CI 的使用](img/15ba13d55c574ba776d1a6807497ce8a.png)

**步骤 3** - 接下来，它将打开“调度新管道”屏幕，填写字段并单击“*保存管道计划”*按钮 -

![GitLab CI 的使用](img/ca48ece69376dee7082356604c651130.png)

**步骤 4** - 现在，您将看到计划运行的管道 -

![GitLab CI 的使用](img/0faf49ff690ccaa27609efc6d4407a7e.png)

## 将 GitLab 与 Kubernetes 集群连接

Kubernetes 集群可用于以简单的方法审查和部署应用程序、运行管道等。您可以通过将您的 GitLab 帐户与 Google Kubernetes Engine (GKE) 关联来为您的项目创建新集群。

可以按照以下步骤创建新的 Kubernetes 集群 -

**第 1 步**- 登录您的 GitLab 帐户并转到您的项目 -

![GitLab CI 的使用](img/39828c64e14b75207a84122a383eb335.png)

**步骤 2** - 单击*CI/CD*选项卡下的*Kubernetes*选项-

*![GitLab CI 的使用](img/07767341764c4f694f9aabb702997983.png)

**步骤 3** - 接下来，单击*“添加 Kubernetes 集群”*按钮 -

![GitLab CI 的使用](img/879f1dd2909452c443559e14740999d3.png)

**步骤 4** - 单击*“在 GKE 上创建”*按钮以在 Google Kubernetes Engine 上创建新的 Kubernetes 集群 -

![GitLab CI 的使用](img/d661c9d4a61cb8536ccd1a739d7ccc9d.png)

**步骤 5** - 如果您有 Google 帐户，请使用该帐户登录以输入 Kubernetes 集群的详细信息，或者创建一个新的 Google 帐户 -

![GitLab CI 的使用](img/6bdff40137ab191342ac60ad75d6ee17.png)

**步骤 6** - 现在在 Kubernetes 集群的字段中输入值 -

![GitLab CI 的使用](img/3d8edf6f8fd7b0d57363d68df78ac57e.png)

**步骤 7** - 在字段中添加值之前，您需要在 Google Cloud Platform 控制台中创建的项目 ID 来托管 Kubernetes 集群。要创建 ID，请单击上图中突出显示的“*查看您的项目”链接。*它将打开下面的屏幕，然后单击*“我的项目”*菜单，然后单击加号（+）图标来创建一个新项目 -

![GitLab CI 的使用](img/e51df41776254ef460dc28ca3b8b00aa.png)

**步骤 8** - 现在输入项目名称并单击*“创建”*按钮 -

![GitLab CI 的使用](img/9249a040983c5148039d6545f2a8ca75.png)

**步骤 9** - 您将获得将托管 Kubernetes 集群的项目的 ID -

![GitLab CI 的使用](img/b017740ba9dd662564c270a045b0361d.png)

**步骤 10** - 在 Kubernetes 集群字段中输入值以及 Google Cloud Platform 项目 ID，然后单击“*创建 Kubernetes 集群”*按钮 -

![GitLab CI 的使用](img/75b1db613a3c2725a6105ec1d75d7576.png)*******