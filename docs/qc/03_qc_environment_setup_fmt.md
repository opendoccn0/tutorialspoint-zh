# HP 质量中心 - 环境设置

---

## HP 质量中心设置

`HP Quality Center` 环境设置是一个复杂的过程，它不是我们在 `Windows` 操作系统上执行的常规安装。

企业安装将是分布式的，但是出于学习/评估的目的，可以在独立服务器上安装 `HP-ALM 11.5x` 的试用版。人们还应该需要仔细考虑先决条件才能成功安装。

## 安装 QC 的先决条件

出于评估目的，客户端和服务器可以驻留在同一系统上，在本章中，我们将进行此类安装。

### 支持的 Windows 操作系统

仅支持以下 `Windows` 操作系统列表，因此必须确保 `HPALM` 仅安装在以下 `Windows` 操作系统之一上 -

*   `Microsoft Windows Server 2008` 企业版 `SP2` 32 位/64 位
*   `Microsoft Windows Server 2008 R2` 企业 `SP1` 64 位
*   `Microsoft Windows Server 2012` 标准版 64 位
*   `Microsoft Windows Server 2012 R2` 标准版 64 位

### 支持的数据库

在继续安装 `HP-ALM` 之前，请确保您的系统中安装了以下数据库之一：

*   `Oracle 10.2.0.5`
*   `Oracle 11.2.0.3`
*   `Oracle 11.2.0.4`
*   `Microsoft SQL Server 2005 SP4`
*   `Microsoft SQL Server 2008 R2 SP1`
*   `Microsoft SQL Server 2008 R2 SP2`

### 支持的应用程序服务器

确保服务器已安装以下任何应用程序服务器 -

*   `Apache 2.2`
*   `Microsoft IIS 7.0`
*   `Microsoft IIS 7.5`
*   `Microsoft IIS 8.0`
*   `Microsoft IIS 8.5`

### 支持的浏览器

`HP ALM` 只能通过使用基于 `Active X` 的浏览器进行访问，因此 `Internet Explorer` 是唯一受支持的浏览器 -

*   `Microsoft Internet Explorer 8`
*   `Microsoft Internet Explorer 9`
*   `Microsoft Internet Explorer 10`
*   `Microsoft Internet Explorer 11`

## 下载 HP-ALM

以下是从 `HP` 网站下载 `HP-ALM` 30 天试用版的步骤。

**步骤 1** - 启动以下 URL - `http://www8.hp.com/us/en/software-solutions/software.html?compURI=1174315`

**步骤 2** - 单击“试用和演示”并选择“`HP Application LifeCycle Management 11.50` 英语软件电子媒体评估”，如下所示 -

![下载步骤1](img/6c82b60da5213c645f5d0a1030883791.png)

**步骤 3** - 填写所有必要的详细信息，然后单击“下一步”，如下所示 -

![下载步骤2](img/c22911a806705c55be7b4e728d75e81b.png)

**步骤 4** - 接受软件条款并单击“下一步”，如下所示

![下载步骤3](img/ba98cb8878511df5df09d518ef6b1466.png)

**步骤 5** - 出现下载链接并选择您要安装的适当版本（`Windows/Unix`）

![下载步骤4](img/8b228ce25097025bf4cfd0fdb90d4008.png)

## 安装 HP-ALM

**步骤1** - 下载 `ISO` 文件后，解压内容，解压后，文件夹结构如下所示 -

![安装步骤1](img/f956c5825be78cffc311e994f236a395.png)

**步骤 2** - 欢迎屏幕打开后，单击“下一步”按钮，如下所示。继续单击“下一步”按钮，直到到达“完成”屏幕。

![安装步骤2](img/fe86e085566727b71f76b3d67b078c9d.png)

**步骤 3** - 完成后，`HP ALM Platform` 配置向导将打开，如下所示。

![安装步骤3](img/ba35ee131660f8634496029015881f5b.png)

**步骤 4** - 许可证密钥选项卡打开，用户需要选择“应用程序生命周期管理”，以便我们可以访问该软件包的所有功能。

![安装步骤4](img/1d48196b0f0b7b9bdde3ada4f72ccb00.png)

**步骤 5** - 集群配置选项卡打开并选择独立，因为我们将在独立主机中安装所有服务，而不是作为分布式系统。

![安装步骤5](img/e6ac69395bc73eaee8fef386c81ae149.png)

**步骤 6** - 安全选项卡打开。您需要在此处键入密码，密码至少包含 12 个字符。

![安装步骤6](img/56c166eae5df160b91d7b0059aeffd1a.png)

**步骤 7** - 应用程序服务器选项卡打开。选择“`Jboss Application Server`”并允许所有其他值作为默认值。

![安装步骤7](img/7428af62d770d03cb840c23187765168.png)

**步骤 8** - `HP ALM Platform` 服务选项卡打开。将其留空，以便将您的 `Windows` 登录用作启动 `ALM` 服务的用户 `ID`。

![安装步骤8](img/a6c8b92053646c1af88fac3ae065de30.png)

**步骤 9** - `Web` 服务器选择窗口打开。我们将使用 `JBOSS` 作为 `Web` 服务器。因此，我们不需要选择任何内容，只需单击“下一步”按钮即可。

![安装步骤9](img/d7d3b0a0ca194525cc6775b93ac5c282.png)

**步骤 10** - 如果您想安装示例应用程序“`Mercury Tours`”，请选择并单击“下一步”。

![安装步骤10](img/d3b5f314a4373872aa8a553778ed831d.png)

**步骤 11** - 对于邮件服务器配置，添加您的 `SMTP` 或 `MS IIS SMTP` 服务器名称或选择“无”并单击“下一步”。此服务器设置将使您能够通过电子邮件与其他 `QC` 用户交互，或者根据设置触发电子邮件。

![安装步骤11](img/b38702d5805d5605a3b031602d2c9e1f.png)

**步骤 12** - 选择正确的数据库服务器配置。请注意，该数据库与服务器上已安装的数据库相对应。用户凭据应具有在服务器上创建数据库的权限。仅当所有字段值都正确时，才会进入下一个屏幕。

![安装步骤12](img/b5da60284add894f432420fe2a69abfb.png)

**步骤 13** - 站点管理数据库架构配置窗口打开。确保您提供唯一的数据库架构名称，其中将存储 `QC` 的所有管理数据。

![安装步骤13](img/c30d9a249220f566466dbe76f883c7c1.png)

**步骤 14** - 输入站点管理员用户凭据。不要忘记记住这些凭据，以便您可以在成功安装后使用这些凭据登录 `QC`。

![安装步骤14](img/1c6eb4d836d2f07151a6df1c264413ad.png)

**步骤 15** - 文件存储库路径是保存我们创建的所有 `QC` 相关资产的位置。

![安装步骤15](img/f8c7b0b2057a031b93a1e5a75e8daeb3.png)

**步骤 16** - 安装摘要窗口打开，显示所选配置的完整摘要。如果用户希望进行任何更改，那么他可以通过返回到上一个窗口来完成。

![安装步骤16](img/5bb670ec140b09d24ba32ab1533b0c26.png)

**步骤 17** - 应用配置显示所选组件将使用所选配置进行安装。完成后，如果安装成功，则会向用户抛出该消息。

![安装步骤17](img/74610c14534f6816ee510bf29f4580e7.png)

## 启动 HP-ALM

**步骤 1** - 成功安装 `HP-ALM` 后，可以从“开始”菜单启动 `ALM`，如下所示。

![安装步骤18](img/df0db2f6c17be06bfb59097d4f54c9d5.png)

**步骤 2** - 安装后，我们还可以通过在 `Internet Explorer` 中键入以下 `URL` 来启动 `ALM` - `http://localhost:8181/qcbin/`

`ALM` 将打开，如下所示。

![安装步骤19](img/1d387a97af8b97364bed23afe52d3d72.png)