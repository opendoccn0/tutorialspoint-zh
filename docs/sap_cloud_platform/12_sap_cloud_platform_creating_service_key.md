# SAP Cloud Platform - 创建服务密钥

* * *

服务密钥在应用程序中用于直接与服务实例通信。当为服务配置服务密钥时，来自其他空间的应用程序、外部实体可以使用服务密钥访问您的服务。可以使用 SAP Cloud cockpit 或 Cloud Foundry 命令行界面创建服务密钥。

要使用 SAP Cloud 主控室创建服务密钥，请导航到已创建服务实例的空间，然后转至服务 → 服务市场

![服务市场](img/6d5be10cee98c5db6db26e96525a09eb.png)

选择要创建服务密钥的服务 → 选择必须为其创建服务密钥的实例 → 左侧导航到服务密钥选项卡。

![服务键](img/f8742f51891bbb55b99277efd5011e0f.png)

例如，要创建服务密钥，请单击“创建服务密钥”按钮。输入服务密钥的名称 → 可以选择输入配置参数 → 保存

![参数保存](img/2d2bef4de088c450ecfcc7950d2edd00.png)

要使用 Cloud Foundry 命令行界面创建服务密钥，您需要运行以下命令 -

```
cf create-service-key SERVICE_INSTANCE SERVICE_KEY {-c PARAMETERS_AS_JSON}..

```

现在，输入以下参数 -

*   **SERVICE_INSTANCE** - 这显示服务实例的名称。

*   **SERVICE_KEY** - 您需要提及服务密钥的名称。

*   **-c** - （可选）这里您需要在有效的 JSON 对象中提供特定于服务的配置参数