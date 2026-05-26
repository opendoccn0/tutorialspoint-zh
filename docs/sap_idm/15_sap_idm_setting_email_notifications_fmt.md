# SAP IDM - 设置电子邮件通知

您可以使用 SAP 配置框架中提供的通知包在 SAP Identity Management 8.0 中设置电子邮件通知。Developer Studio 中提供了一个包 `com.sap.idm.util.notification`，其中包含通知包和启用通知的模板。

## 配置电子邮件通知

要配置电子邮件通知，您需要传递 `NOTIFYEVENT` 包常量的值并将其指向通知模板。您有以下可用的通知事件类型：

- `NOTIFYEVENT_ASSIGNMENT_COMPLETED` - 发送与分配权限相关的通知
- `NOTIFYEVENT_ASSIGNMENT_FAILED` - 发送与失败分配相关的通知
- `NOTIFYEVENT_ASSIGNMENT_REVOKED` - 发送与访问删除相关的通知
- `NOTIFYEVENT_PASSWORD_CHANGED` - 发送与密码更改相关的通知
- `NOTIFYEVENT_USER_MODIFIED` - 发送与修改用户帐户相关的通知
- `NOTIFYEVENT_USERACCOUNT_CREATED` - 发送与用户帐户相关的通知
- `NOTIFYEVENT_USERACCOUNT_DELETED` - 发送有关用户删除的通知
- `NOTIFYEVENT_USERACCOUNT_DISABLED` - 发送与用户帐户禁用相关的通知
- `NOTIFYEVENT_USERACCOUNT_ENABLED` - 启用用户通知

要使用此通知事件，您需要在 IdM Developer Studio 中签出包并创建流程。

![创建流程](img/c604199d0aaf8dacce9fb49c4b3b5970.png)

## 配置通知事件类型

配置通知事件类型后，您需要在通知包常量中添加邮件模板名称。

![通知包常量](img/334e7bb72df1ac89d772e3dc832e53ab.png)