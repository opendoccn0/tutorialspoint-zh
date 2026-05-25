# SAP Ariba - 安全详细信息

* * *

您需要保护敏感信息并加密配置文件中的信息来保护它。Ariba 买家配置文件可能包含敏感信息，例如计算机名称、密码或个人信息。所有这些值都是纯文本格式，为了保护，这些值应该被加密。

您可以使用**aribaencrypt**命令并提供一个字符串作为参数。这将使用加密值更新 config/parameter.table。

### 例子

使用 aribaencrypt-key <密钥>。这里，key是Parameters.table中现有参数的名称。这将要求您确认操作并进行确认后，密钥已正确加密并存储在Parameters.table中。不需要进一步的步骤。

## 保护 Ariba 管理员任务的安全

您需要使用以下方法通过 Ariba Administrator 保护数据 -

*   应使用 ExecutePermissionPull 集成事件保护 Ariba 管理员对集成事件和计划任务的访问。

*   还可以通过使用“EditPermissionPull”集成事件来实现文件级安全性。

*   为了确保管理员任务的安全，您需要在工作区配置文件中更改工作区和任务权限。

![管理员任务](img/4cde733fd942af6a0191971dc43d3434.png)

您还需要保护 Ariba 配置中的不同对象。这可以通过为 ObjectPermission.csv 文件中的对象分配读取和编辑权限来完成。

使用默认配置时，ObjectPermission.csv 文件位于以下目录中 -

***config/variants/Plain/partitions/None/data/ObjectPermission.csv***

ObjectPermission.csv 文件包含以下字段 -

![字段说明](img/5b39dc1d341b5a00afae2f5f603af26e.png)