# Docker-云

* * *

Docker Cloud 是 Docker 提供的一项服务，您可以在其中执行以下操作 -

*   **节点**- 您可以将 Docker 云连接到现有的云提供商（例如 Azure 和 AWS），以在这些环境中启动容器。

*   **云存储库**- 提供一个可以存储您自己的存储库的地方。

*   **持续集成**- 连接**Github**并构建持续集成管道。

*   **应用程序部署**- 部署和扩展基础设施和容器。

*   **持续部署**- 可以自动化部署。

## 入门

您可以访问以下链接开始使用 Docker Cloud - [https://cloud.docker.com/](https://cloud.docker.com/)

![码头云](img/a215635719353609e9b8b9b87496abe5.png)

登录后，您将看到以下基本界面 -

![基本接口](img/196840eba136dd66e8978aff963f57e4.png)

## 连接到云提供商

第一步是连接到现有的云提供商。以下步骤将向您展示如何与 Amazon 云提供商连接。

**步骤 1** - 第一步是确保您拥有正确的 AWS 密钥。**这可以从aws**控制台获取。使用以下链接登录您的**aws帐户 -** [https://aws.amazon.com/console/](https://aws.amazon.com/console/)

![AWS 管理控制台](img/7e77705c5e620b24a631b212d2fd298c.png)

**步骤 2** - 登录后，转到安全凭证部分。记下将从 Docker Hub 使用的访问密钥。

![安全凭证部分](img/7effc18ea277999fbeaf6b322f310ad7.png)

**步骤 3** - 接下来，您需要在**aws**中创建一个允许 Docker 查看 EC2 实例的策略。转到**aws**中的配置文件部分。单击**创建策略**按钮。

![创建策略](img/07e78e16ba3af1ed60a3189fe12305ed.png)

**步骤 4** - 单击“创建您自己的策略”并将策略名称指定为**dockercloudpolicy**并指定策略定义，如下所示。

```
{ 
   "Version": "2012-10-17", 
   "Statement": [ { 
      "Action": [ 
         "ec2:*", 
         "iam:ListInstanceProfiles" 
      ], 
      "Effect": "Allow", 
      "Resource": "*" 
   } ] 
}

```

![审查政策](img/f6ed9bb385bcce64cda274394ce5ebbf.png)

接下来，单击**创建策略**按钮

**步骤 5** - 接下来，您需要创建一个**角色**，Docker 将使用该角色在 AWS 上启动节点。为此，请转到AWS 中的**“角色”**部分，然后单击**“创建新角色”**选项。

![创建新角色](img/7c3fd6810c2bd2d79b79356257ab5893.png)

**步骤 6** - 将角色名称命名为**dockercloud-role**。

![下一步](img/3f116ec6657dd9ed3cc56c95ed80322f.png)

**步骤 7** - 在下一个屏幕上，转到“跨账户访问角色”并选择“在您的账户和第三方 AWS 账户之间提供访问”。

![选择角色类型](img/fc90a7062969cd42228e5fce50593b40.png)

**步骤 8** - 在下一个屏幕上，输入以下详细信息 -

*   在帐户 ID 字段中，输入 Docker 云服务的 ID：689684103426。
*   在外部 ID 字段中，输入您的 Docker Cloud 用户名。

![账户外部ID](img/af9aa47dcc1693b22f933a75c9f605f8.png)

**步骤 9** - 然后，单击**“下一步”**按钮，并在下一个屏幕上附加在先前步骤中创建的策略。

![附上政策](img/aafc7185b0186cdb1b3af8237b9568c1.png)

**步骤 10** - 最后，在创建角色时的最后一个屏幕上，确保复制创建的**arn角色。**

```
arn:aws:iam::085363624145:role/dockercloud-role

```

![创建角色名称 ARN](img/4d3fe1d4d9678f4082885d3895d0e55c.png)

**步骤 11** - 现在返回**Docker Cloud**，选择**Cloud Providers**，然后单击Amazon Web Services 旁边的**插头符号。**

![云提供商](img/bda05cadb9d8bab93f0cead59332d3d0.png)

输入**arn**角色并单击**“保存”**按钮。

![AWS 凭证](img/5a3aa40a7a80ef03290781390e5aabfc.png)

保存后，与AWS的集成就完成了。

![与 AWS 集成](img/07de7ce4bdfff27ce326b48530910f55.png)

## 设置节点

与 AWS 的集成完成后，下一步就是设置节点。转到 Docker Cloud 中的节点部分。请注意，节点的设置将首先自动设置节点集群。

**步骤 1** - 转到 Docker Cloud 中的节点部分。

![节点部分](img/6aa9c889ab197bc875dbd03c89da835f.png)

**步骤 2** - 接下来，您可以提供将在 AWS 中设置的节点的详细信息。

![节点集群向导](img/f1d5bad0d066b3d52d185bcbd2b7c836.png)

然后，您可以单击屏幕底部显示的启动节点集群。部署节点后，您将在“节点集群”屏幕中收到通知。

![行动](img/1660193e18422fb2e23121e715118d4c.png)

## 部署服务

部署节点后的下一步是部署服务。为此，我们需要执行以下步骤。

**步骤 1** - 转到Docker Cloud 中的**服务部分**。单击**创建**按钮

![服务组](img/a353ba7a3862de3c0f5435320b4d5d57.png)

**步骤 2** - 选择所需的服务。在我们的例子中，我们选择**mongo**。

![蒙戈](img/d91befd7e4dbfe4fa2b80df3c55df637.png)

**步骤 3** - 在下一个屏幕上，选择**“创建和部署”**选项。这将开始在您的节点集群上部署**Mongo**容器。

![创建部署](img/1f32dcc69d151a60175aa3962ffa3eeb.png)

部署后，您将能够看到容器处于运行状态。

![容器处于运行状态](img/e474d9c474612e5bef434eb509b9b697.png)