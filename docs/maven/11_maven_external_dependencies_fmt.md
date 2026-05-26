# Maven - 外部依赖项

如您所知，Maven 使用存储库的概念进行依赖关系管理。但是，如果任何远程存储库和中央存储库中都不存在依赖关系，会发生什么情况？Maven 使用外部依赖的概念为这种情况提供了答案。

例如，让我们对“创建 Java 项目”一章中创建的项目进行以下更改。

*   将`lib`文件夹添加到 `src` 文件夹中。
*   将任何 jar 复制到 `lib` 文件夹中。我们使用了`ldapjdk.jar`，它是用于 LDAP 操作的帮助程序库。

现在我们的项目结构应如下所示 -

![外部存储库项目结构](img/6f2922e8d8e1faad0e8dc567a5ebcc25.png)

在这里，您拥有自己的库，特定于项目，这是常见情况，它包含 jar，可能无法在任何存储库中供 Maven 下载。如果您的代码在 Maven 中使用此库，则 Maven 构建将失败，因为它无法在编译阶段下载或引用此库。

为了处理这种情况，我们使用以下方式将此外部依赖项添加到 maven `pom.xml`中。

```xml
<project xmlns = "http://maven.apache.org/POM/4.0.0" 
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 
   http://maven.apache.org/maven-v4_0_0.xsd">
   <modelVersion>4.0.0</modelVersion>
   <groupId>com.companyname.bank</groupId>
   <artifactId>consumerBanking</artifactId>
   <packaging>jar</packaging>
   <version>1.0-SNAPSHOT</version>
   <name>consumerBanking</name>
   <url>http://maven.apache.org</url>

   <dependencies>
      <dependency>
         <groupId>junit</groupId>
         <artifactId>junit</artifactId>
         <version>3.8.1</version>
         <scope>test</scope>
      </dependency>

      <dependency>
         <groupId>ldapjdk</groupId>
         <artifactId>ldapjdk</artifactId>
         <scope>system</scope>
         <version>1.0</version>
         <systemPath>${basedir}\src\lib\ldapjdk.jar</systemPath>
      </dependency>
   </dependencies>

</project>
```

查看上面示例中的 `dependency` 下的第二个 `dependency` 元素，它清除了以下有关外部依赖关系的关键概念。

*   外部依赖项（库 jar 位置）可以像其他依赖项一样在 `pom.xml` 中配置。
*   指定与库名称相同的 `groupId`。
*   指定与库名称相同的`artifactId`。
*   将范围指定为 `system`。
*   指定相对于项目位置的 `systemPath`。

希望现在您清楚外部依赖关系，并且能够在 Maven 项目中指定外部依赖关系。