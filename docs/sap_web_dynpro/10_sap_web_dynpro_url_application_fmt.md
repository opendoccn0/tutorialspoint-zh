# SAP Web Dynpro - 应用程序的 URL

---

在 Web Dynpro 应用程序中，URL 是自动生成的。您可以在“属性”选项卡中找到应用程序的 URL。URL 结构可以有两种类型：

*   **SAP 命名空间**

    ```
    <schema>://<host>.<domain>.<extension>:<port>/sap/bc/webdynpro/<namespace>/<application name>
    ```

*   **自定义命名空间**

    ```
    <schema>://<host>.<domain>.<extension>:<port>/abc/klm/xyz/<namespace>/webdynpro/<application name>
    <schema>://<host>.<domain>.<extension>:<port>/<namespace>/webdynpro/<application name>
    ```

### 参数说明

其中：

*   `<schema>` - 定义访问应用程序的协议（`http` 或 `https`）。
*   `<host>` - 定义应用程序服务器的名称。
*   `<domain>` 和 `<extension>` - 在一个通用名称下定义多个主机。
*   `<port>` - 如果使用标准端口 `80` (http) 或 `443` (https)，则可以省略。

您应该在 Web Dynpro 应用程序 URL 中指定完全限定域名 (FQDN)。

## 例子

*   应用程序 1：`http://xyz.sap.corp:1080/sap/bc/webdynpro/sap/myFirstApp/`
*   应用程序 2：`http://xyz.sap.corp:1080/sap/bc/webdynpro/sap/mySecondApp/`

要检查完全限定域名，请使用 T 代码 `SE80` 转至 ABAP 开发环境中的 Web Dynpro 资源管理器，然后从 Web Dynpro 组件/界面的导航树中选择 Web Dynpro 应用程序，然后检查管理数据中的 URL。您还需要检查 URL 字段中的路径详细信息。它应包含完整的域名和主机名。

![SAP 菜单](img/0fc85bf24f62a04227d4f96910641ab9.png)

![对象导航器详细信息](img/950b523f50d751750316859de13dd6c9.png)

## 为什么应使用完整域名？

*   您需要一个域来设置 cookie。
*   您应该在 https 模式下使用 FQDN 作为证书和 SSL 协议。
*   对于门户集成，使用域关系代码。