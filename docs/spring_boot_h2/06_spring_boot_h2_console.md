# Spring Boot 和 H2 - 控制台

* * *

与上一章[应用程序设置](/spring_boot_h2/spring_boot_h2_project_setup.htm)一样，我们已经在 Spring Boot 项目中创建了所需的文件。**现在让我们更新位于src/main/resources**和**pom.xml**中的 application.properties以使用不同版本的**maven-resources-plugin**。

*应用程序属性*

```
spring.datasource.url=jdbc:h2:mem:testdb

```

*pom.xml*

```
...
<build>
   <plugins>
      <plugin>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-maven-plugin</artifactId>
      </plugin>
      <plugin>
         <groupId>org.apache.maven.plugins</groupId>
         <artifactId>maven-resources-plugin</artifactId>
         <version>3.1.0</version>
      </plugin>
   </plugins>
</build>
...

```

## 运行应用程序

在 eclipse 中，运行应用程序设置期间准备的**员工应用**[程序配置](/spring_boot_h2/spring_boot_h2_project_setup.htm)

Eclipse 控制台将显示类似的输出。

```
[INFO] Scanning for projects...
[INFO] 
[INFO] -----------------< com.tutorialspoint:sprint-boot-h2 >------------------
[INFO] Building sprint-boot-h2 0.0.1-SNAPSHOT
[INFO] --------------------------------[ jar ]---------------------------------
...
  .   ____          _            __ _ _
 /\\ / ___'_ __ _ _(_)_ __  __ _ \ \ \ \
( ( )\___ | '_ | '_| | '_ \/ _` | \ \ \ \
 \\/  ___)| |_)| | | | | || (_| |  ) ) ) )
  '  |____| .__|_| |_|_| |_\__, | / / / /
 =========|_|==============|___/=/_/_/_/
 :: Spring Boot ::                (v2.5.2)

...
2021-07-24 20:51:11.347  INFO 9760 --- [  restartedMain] o.s.b.w.embedded.tomcat.TomcatWebServer
: Tomcat initialized with port(s): 8080 (http)
...
2021-07-24 20:51:11.840  INFO 9760 --- [  restartedMain] o.s.b.a.h2.H2ConsoleAutoConfiguration 
: H2 console available at '/h2-console'. Database available at 'jdbc:h2:mem:testdb'
...
2021-07-24 20:51:14.805  INFO 9760 --- [  restartedMain] o.s.b.w.embedded.tomcat.TomcatWebServer
: Tomcat started on port(s): 8080 (http) with context path ''
2021-07-24 20:51:14.823  INFO 9760 --- [  restartedMain] c.t.s.SprintBootH2Application
: Started SprintBootH2Application in 7.353 seconds (JVM running for 8.397)

```

服务器启动并运行后，在浏览器中打开**localhost:8080/h2-console并单击“测试连接”以验证数据库连接。**

![h2 控制台登录](img/e993fc4cb9a7afd62e1eef826b73302e.png)

单击“连接”按钮，H2 数据库窗口将出现，如下所示 -

![h2 控制台](img/e530e140f9b65f2fd2bde03fe2c91a89.png)