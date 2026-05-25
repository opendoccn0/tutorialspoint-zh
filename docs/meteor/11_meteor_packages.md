# 流星 - 套餐

* * *

Meteor 提供了数千个社区包，您可以在开发应用程序时使用它们。

## 添加包

[您可以在这里](https://atmospherejs.com/)查看官方 Meteor 软件包服务器。只需搜索您需要的包并将其添加到命令提示符窗口中即可。例如，如果您想将**http**包添加到您的应用程序中，您可以通过运行以下代码来完成：

```
C:\Users\username\Desktop\meteorApp>meteor add http

```

## 删除包

类似的原理可用于删除包 -

```
C:\Users\username\Desktop\meteorApp>meteor remove http

```

## 更新包

您可以运行以下代码更新包 -

```
C:\Users\username\Desktop\meteorApp>meteor update http

```

## 检查当前包

您还可以检查当前应用程序正在使用哪些软件包。

```
C:\Users\username\Desktop\meteorApp>meteor list

```

## 套餐维护

如果一个包的名称中带有**: ，则表示它是一个社区包，而没有前缀的包则由 Meteor 开发组维护。**

### 添加Meteor开发组包

```
C:\Users\username\Desktop\meteorApp>meteor add http

```

### 添加社区包

```
C:\Users\username\Desktop\meteorApp>meteor add cfs:http-methods

```