# SAP BO 管理 - 工具

* * *

SAP BusinessObjects 附带了一组**管理工具**，用于在 BI 环境中执行各种管理任务。

最常见的 BO 管理工具包括 -

## 中央管理控制台 (CMC)

CMC 是一种基于 Web 的管理工具，用于执行用户、内容和服务器管理。您可以使用 CMC 设置安全设置、定义监控和审核策略、创建和管理与数据源的连接、设置警报和事件管理、管理许可证类型和其他活动。

CMC 的默认 URL 是**http://servername/BOE/CMC/**。

一旦您点击上面的 URL，屏幕将显示如下所示 -

![羧甲基纤维素钠](img/aef5ab908b0a2b6af9a0e24c26cf72cc.png)

## 中央配置管理器 (CCM)

CCM工具用于管理集群环境中的服务器。您可以使用 CCM 图形用户界面 (GUI) 或使用命令行来管理服务器。CCM 可用于创建新节点或停止/启动 Web 应用程序服务器。它还用于在 BO 环境中进行故障排除和配置节点。

要访问 CCM，您需要登录到 BO 服务器并导航到所有程序 → SAP BusinessObjects BI 平台 → 中央配置管理器。

当您按照上述路径操作时，将出现一个屏幕，如下所示 -

![CCM](img/cb0cd4f69cd57fffe555f8e559670b5f.png)

当您打开 CCM 时，它会显示服务显示名称、版本、状态和服务描述，如下所示 -

![连续CM服务](img/6ae51f6d6dba8e10cf690518fb52c6dc.png)

## 促销管理工具

在 BO 4.x 环境中，促销管理向导仅是 CMC 控制台的一部分。这用于将 BO 环境对象从源系统提升到目标系统。使用的常见对象有 Universe、连接、用户/组和 BI 报告。

CMC 中的促销管理工具将出现以下屏幕。

![促销管理工具](img/4a439ae1bb4e964041dfbe5fe0f94f21.png)

您可以在 CMC 的促销管理下创建新的促销作业，如下所示 -

![促销管理工具CMC](img/3aedf37ef508c14e44f94ba08ca8dfd2.png)

## 升级管理工具（UMT）

该工具用于将BO对象从BO导出并升级到BO 4.x环境。它以前称为导入向导。您可以使用升级管理工具升级 BO 对象，例如用户帐户、组、文件夹、报告、Universe、安全性和其他对象。要访问 UMT，您需要登录 BO 服务器并导航到所有程序 → SAP BusinessObjects BI 平台 → 升级管理工具。

升级管理工具出现的屏幕如下 -

![升级管理工具](img/83577d3b912463f47570f47bf542b613.png)

当您单击升级管理工具时，它会打开用户界面以执行完整或增量升级，如下所示 -

![升级管理工具UMT](img/0c5cb1843a0fefb8bd8254f13eed2cf1.png)

## 存储库诊断工具 (RDT)

您可以使用存储库诊断工具 (RDT) 工具执行扫描、诊断和修复中央管理服务器 (CMS) 系统数据库和文件存储库服务器 (FRS) 文件存储上出现的不一致问题。

建议您在禁用修复选项的情况下运行 RDT，以查找生产环境中的底层系统问题。

您可以执行 RDT，如下所述 -

*   在 WINDOWS 上 - “reposcan.exe”位于“<安装目录>\BusinessObjects Enterprise 12.0\win64_x64\”中

*   RepoScan 用法为 - reposcan.exe -dbdriver <dbdriver> -dbkey <cluster_key> -connect <dbconnectstring> -inputfrsdir <inputfrsdir> -outputfrsdir <outputfrsdir> [选项...]

*   在 UNIX 上 - “boe_reposcan.sh”位于“<INSTALLDIR>/bobje/”中

*   RepoScan 用法为 - $BOBJDIR/boe_reposcan.sh -dbdriver <dbdriver> -dbkey <cluster_key> -connect <dbconnectstring> -inputfrsdir <inputfrsdir> -outputfrsdir <outputfrsdir> [选项...]

*   对于所有操作系统，选项列表都是相同的，除了 Unix 上不存在的 dbdriver“sqlserverdatabasesubsystem”。

## 系统配置向导

使用系统配置向导，您可以轻松配置BO环境部署。通过使用此向导，您可以执行基本配置选项，如下所述 -

*   您可以定义服务器在 BO 环境中自动启动。

*   您可以优化部署，以利用有限的系统资源获得最大性能。

默认设置是在您登录中央管理控制台 (CMC) 时自动运行向导，但是，可以使用向导更改此设置。您可以通过导航到 CMC 中的管理选项来更改向导中的此设置。

![系统配置向导](img/84b031ad8314e914c9bf616e64b262b4.png)

## 查询生成器

查询生成器是 SAP BusinessObjects 环境中的管理工具之一。通过使用它，您可以查询 BusinessObjects 存储库，并从存储在与 Universe、报告、用户等相关的存储库中的元数据中获取所需的信息。您无法直接使用 SQL 查询来查询此信息。

您可以使用以下链接**https://<servername>/ AdminTools/querybuilder**。

下面给出了将显示的各个屏幕 -

![查询生成器](img/0ec622cf36125e053a46972628a5e70d.png)

![查询生成器服务](img/2d9767275b8e454b29110ddb6fd490ab.png)