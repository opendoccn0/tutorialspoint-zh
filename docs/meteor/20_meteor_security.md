# 流星 - 安全

* * *

在本章中，我们将学习如何保护我们的应用程序以及开发应用程序时应考虑的事项。

## 自动发布和自动安全

**Autopublish**是一个自动将数据库中的所有数据发布到客户端的包。这是一个在生产时应该禁用的便利。可以从命令提示符禁用它。

```
C:\Users\username\Desktop\meteorApp>meteor remove autopublish

```

您可以使用**Meteor.publish()**和**Meteor.subscribe()**方法向客户端发布一些数据，我们将在发布和订阅章节中介绍这些方法。

**Insecure**是一个允许在开发人员控制台中编写 MongoDB 命令的软件包，以便应用程序的每个用户都能够访问数据库。可以通过在命令提示符中运行以下命令来删除该软件包。

```
C:\Users\username\Desktop\meteorApp>meteor remove insecure

```

良好的做法是在开始开发应用程序后立即删除这两个包，这样您以后就不必更改和更新代码。

## 使用服务器端方法

您应该始终在服务器上创建您的方法。您可以通过在服务器上使用**Meteor.methods()**和在客户端上使用**Meteor.call()来完成此操作。**我们将在“方法”章节中了解更多相关信息。

## 额外的安全保障

如果您想为您的应用程序添加额外的安全层，您应该考虑使用其他一些 Meteor 包，例如 -

*   [浏览器策略](https://atmospherejs.com/meteor/browser-policy)可用于控制应加载到您的应用程序的外部资源。

*   [检查](https://atmospherejs.com/meteor/check)包可用于在处理用户输入类型之前检查用户输入类型。

*   [Audit Arguments Check](https://atmospherejs.com/meteor/audit-argument-checks)是一个包，可确保在处理之前正确检查所有参数。如果您错过了某些参数，此包会通知您。

*   [聚酯薄膜](https://atmospherejs.com/?q=Mylar%20)包装可以增加一些额外的安全层。如果您需要这种保护，您可以查看它们。