# EJB - 打包应用程序

* * *

使用EJB 3.0 打包应用程序的要求与J2EE 平台的要求类似。EJB 组件作为 jar 文件打包到模块中，并作为ear 文件打包到应用程序企业归档中。

任何企业应用程序主要由三个组件组成 -

*   **jar** - Java 应用程序存档，包含 EJB 模块、EJB 客户端模块和实用程序模块。

*   **war** - Web 应用程序存档，包含 Web 模块。

*   **ear** - 企业应用程序存档，包含 jar 和 war 模块。

![耳朵](img/8d4d6ebd2873ab92b7581c7897c6cf6d.png)

在 NetBeans 中，创建、开发、打包和部署 J2EE 应用程序非常容易。

在 NetBeans IDE 中，选择**“文件”>“新建项目”>。**在类别**“Java EE”**下选择项目类型，“项目类型”为**“企业应用程序”**。单击**下一步 >**按钮。输入项目名称和位置。单击**完成 >**按钮。我们选择名称为 EnterpriseApplicaton。

选择服务器和设置。保持**选中“创建 EJB 模块”**和**“创建 Web 应用程序模块”**并使用提供的默认名称。单击完成按钮。NetBeans 将在项目窗口中创建以下结构。

![EAR项目](img/2682f47d8bc8ccaaae30ca7f7e176a12.png)

右键单击项目资源管理器中的 Project **Enterprise Application**，然后选择“构建”。

```
ant -f D:\\SVN\\EnterpriseApplication dist
pre-init:
init-private:
init-userdir:
init-user:
init-project:
do-init:
post-init:
init-check:
init:
deps-jar:
deps-j2ee-archive:
EnterpriseApplication-ejb.init:
EnterpriseApplication-ejb.deps-jar:
EnterpriseApplication-ejb.compile:
EnterpriseApplication-ejb.library-inclusion-in-manifest:

Building jar: D:\SVN\EnterpriseApplication\EnterpriseApplication-ejb\dist\EnterpriseApplication-ejb.jar

EnterpriseApplication-ejb.dist-ear:
EnterpriseApplication-war.init:
EnterpriseApplication-war.deps-module-jar:
EnterpriseApplication-war.deps-ear-jar:
EnterpriseApplication-ejb.init:
EnterpriseApplication-ejb.deps-jar:
EnterpriseApplication-ejb.compile:
EnterpriseApplication-ejb.library-inclusion-in-manifest:
EnterpriseApplication-ejb.dist-ear:
EnterpriseApplication-war.deps-jar:
EnterpriseApplication-war.library-inclusion-in-archive:
EnterpriseApplication-war.library-inclusion-in-manifest:
EnterpriseApplication-war.compile:
EnterpriseApplication-war.compile-jsps:
EnterpriseApplication-war.do-ear-dist:

Building jar: D:\SVN\EnterpriseApplication\EnterpriseApplication-war\dist\EnterpriseApplication-war.war

EnterpriseApplication-war.dist-ear:
pre-pre-compile:
pre-compile:
Copying 1 file to D:\SVN\EnterpriseApplication\build
Copying 1 file to D:\SVN\EnterpriseApplication\build
do-compile:
post-compile:
compile:
pre-dist:
do-dist-without-manifest:
do-dist-with-manifest:

Building jar: D:\SVN\EnterpriseApplication\dist\EnterpriseApplication.ear

post-dist:
dist:
BUILD SUCCESSFUL (total time: 1 second)

```

在这里你可以看到，Netbeans 首先准备 Jar，然后是 War，最后是携带 jar 和 war 的 Ear 文件。每个 jar、war 和ear 文件都带有一个**meta-inf**文件夹，以包含符合J2EE 规范的元数据。