# SAP NetWeaver - 设置 NW

要设置 SAP NetWeaver，您必须检查 SAP 站点上的 SAP NetWeaver 产品可用性矩阵 (PAM)。这会告诉您产品的平台可用性、版本类型和维护以及升级持续时间。

SAP 使用 PAM 发布以下有关 SAP 软件版本的信息 -

*   发布类型（例如，标准发布、早期采用发布或自定义开发项目发布）
*   计划可用性
*   维护时间
*   升级路径
*   平台可用性，包括数据库平台和操作系统

要检查 SAP NetWeaver 平台的平台、维护和升级以及发布详细信息，请访问以下 SAP PAM 站点并使用合作伙伴 ID 和密码登录`https://apps.support.sap.com/sap/support/pam`

要检查 SAP NetWeaver `7.4` 的 PAM，请访问以下链接并使用您的 SID 和密码登录。

`https://websmp201.sapag.de/~sapidb/011000358700000552252012E`

本网站提供以下信息 -

*   操作系统/数据库
*   开发者工作场所
*   语言支持
*   浏览器支持

**注意**- SAP NetWeaver `7.4` 版本的 SAP 说明 `1843183`。

## SAP NetWeaver 操作系统/数据库 PAM

在下表中，您可以找到 SAP NetWeaver 平台的操作系统和数据库产品可用性矩阵。沿 Y 轴显示数据库支持及其版本，沿 X 轴显示支持的 Windows 操作系统。

![操作系统](img/6395d0b7e5f7e6c640d24ee1c9a04a2c.png)

*   `AS` - 仅具有整个 SAP NetWeaver 堆栈的应用程序服务器
*   `DB` - 仅数据库服务器
*   `HA` - 仅高可用解决方案
*   `X64` - x64 和 x86_64 代表相同的硬件

## SAP NetWeaver 的桌面和移动浏览器支持

以下是 SAP NetWeaver 版本的`桌面浏览器支持-`

### 微软浏览器

*   `IE 11` 桌面版（推荐）
*   Windows 10 上的 `IE 11` 计划于 2015 年 10 月提供支持
*   `IE 7` - `IE 10` 直至 2016 年 1 月

### 微软边缘

*   计划用于 UI 附加组件 `2.0 SP1` (`SAPUI5 1.32`)。计划向下移植到 UI Add-on `1.0 SP15` (`SAPUI5 1.28`)。

### 火狐浏览器

*   最新的扩展支持发布周期（推荐）
*   最新快速发布周期（有条件支持）

### 谷歌浏览器

*   Windows 的最新发布周期
*   支持 `NW 7.02`、`7.03`、`7.30` 及更高版本

### 苹果浏览器

*   自版本发布之日起在 OS X 上使用 3 年
*   支持 `NW 7.02`、`7.03`、`7.30` 及更高版本

以下是 SAP NetWeaver 版本的`移动浏览器支持-`

*   `iPad` 上的 Apple Safari
*   `iPhone` 上的 Apple Safari
*   三星 Galaxy Tab/S 上的 Google Chrome
*   Samsung Galaxy Tab/S（`A4.4` 及更高版本）上的 Android 浏览器
*   诺基亚 Lumia `930` 上的 Windows Phone `8.1`（有条件支持）
*   诺基亚 Lumia `930` 上的 Windows Phone `10`（计划）
*   黑莓 `Z10/30` 上的黑莓

**注**- 设备和操作系统版本支持自供应商发布之日起 3 年。

支持的 UI 技术 -

*   `SAPUI5`/`OpenUI5`
*   SAP Fiori 应用程序可能有不同的支持

### SAP NetWeaver 开发人员工作场所

*   由 SAP NetWeaver Developer Studio 和 `AS Java` 组成，平台支持有限
*   本地开发和测试能力
*   不支持团队发展
*   没有可通过 Eclipse 更新站点获得的工具更新
*   没有扩展支持

### 语言支持

有关语言可用性的所有信息都可以在产品可用性中找到。

技术发布信息 → 语言 → 产品实例 → 在附加信息中显示链接下的矩阵 (`PAM`)