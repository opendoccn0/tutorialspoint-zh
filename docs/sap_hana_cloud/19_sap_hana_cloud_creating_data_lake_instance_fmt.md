# SAP HANA Cloud - 创建数据湖实例

* * *

您可以创建数据湖来高效、安全地存储、管理和分析大量结构化、半结构化和非结构化数据。

使用 SAP BTP 主控室创建 `Data Lake` 实例。导航至 SAP BTP 主控室 → 选择 SAP HANA Cloud → 创建 → 数据湖。

![数据湖实例](img/6de1360ad1d2bfb2196afa14dd697ed8.png)

提供以下与数据湖实例创建相关的参数 -

## 地点详情

* **组织** - 提供创建实例的 `Cloud Foundry` 组织的名称。
* **空间** - 提供在其下创建实例的 `Cloud Foundry` 空间的名称。

![SAP 通用](img/ee6ac1c04ea8accc13e451d4056ac5bf.png)

## 基本设置

* 实例名称 - 提供 `Data Lake` 实例的名称（实例名称必须以字母数字字符开头和结尾，并且可以包含“-”、“_”和“.”字符）。
* 注意 - `Data Lake` 实例的名称必须与 `SAP HANA` 数据库实例的名称不同。
* 描述 - 实例的简要描述

![名称实例](img/b32f2d72373a1226cea582c476997776.png)

提供其他参数，例如允许的连接、`Data Lake IQ` 设置，然后单击“创建实例”。这将在 `HANA Cloud` 平台中创建一个新的数据湖实例。