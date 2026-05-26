# EmberJS - 应用程序问题

## 概述

可以使用 `Ember.Application` 类来扩展 Ember 应用程序，该类声明和配置有助于构建应用程序的对象。

应用程序在运行时创建 `Ember.ApplicationInstance` 类，该类用于管理其方面，并充当实例化对象的所有者。简而言之，`Ember.Application` 类定义应用程序，`Ember.ApplicationInstance` 类管理其状态。

## 应用程序模型

下表列出了有关模型的更多详细信息：

| 编号 | 型号方式及说明 |
| --- | --- |
| 1 | [依赖注入](/emberjs/app_concrn_dependency_injection.htm)它是一个将一个对象的依赖关系提供给另一个对象的过程，并由 Ember 应用程序用来声明和实例化它们之间的对象和依赖关系类。 |
| 2 | [初始化器](/emberjs/app_concrn_initializers.htm)初始化程序用于在应用程序启动时对其进行配置。 |
| 3 | [服务](/emberjs/app_concrn_services.htm)服务是一个 Ember 对象，可以在应用程序的不同部分中使用。 |
| 4 | [运行循环](/emberjs/app_concrn_run_loop.htm)这是大多数应用程序内部代码发生的区域。 |