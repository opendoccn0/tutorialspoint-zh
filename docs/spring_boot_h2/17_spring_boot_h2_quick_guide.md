# Spring Boot 和 H2 - 快速指南

* * *

# Spring Boot 和 H2 - 概述

## 什么是H2？

H2数据库是一个开源的、嵌入式的、内存中的关系数据库管理系统。它是用 Java 编写的，并提供客户端/服务器应用程序。它将数据存储在系统内存中而不是磁盘中。一旦程序关闭，数据也会丢失。当我们不想保留数据并对整体功能进行单元测试时，可以使用内存数据库。其他一些流行的内存数据库是 HSQLDB 或 HyperSQL 数据库和 Apache Derby。H2 是其他嵌入式数据库中最受欢迎的一种。

## H2数据库的优势

以下是 H2 提供的优势列表 -

*   **无需配置**- Spring Boot 本质上支持 H2，无需额外配置即可配置 H2 数据库。

*   **易于使用**- H2 数据库非常易于使用。

*   **轻量级且快速**- H2 数据库非常轻量级并且位于内存中，速度非常快。

*   **切换配置**- 使用配置文件，您可以轻松在生产级数据库和内存数据库之间切换。

*   **支持标准SQL和JDBC** - H2数据库支持标准SQL的几乎所有功能和JDBC的操作。

*   **基于 Web 的控制台**- H2 数据库可以通过其基于 Web 的控制台应用程序进行管理。

## 配置H2数据库

添加 H2 数据库作为 Maven 依赖项即可。

```
<dependency>  
   <groupId>com.h2database</groupId>  
   <artifactId>h2</artifactId>  
   <scope>runtime</scope>  
</dependency>  

```

虽然，spring boot会自动配置H2数据库。我们可以通过在 application.properties 中指定它们来覆盖默认配置，如下所示。

```
spring.datasource.url=jdbc:h2:mem:testdb  
spring.datasource.driverClassName=org.h2.Driver  
spring.datasource.username=sa  
spring.datasource.password=  
spring.jpa.database-platform=org.hibernate.dialect.H2Dialect
spring.h2.console.enabled=true  

```

## 持久化 H2 数据

如果需要持久存储，则在 application.properties 中添加以下配置。

```
spring.datasource.url=jdbc:h2:file:/data/database
spring.datasource.url=jdbc:h2:C:/data/database    

```

# Spring Boot & H2 - 环境设置

本章将指导您如何准备开发环境以开始使用 Spring 框架。它还将教您如何在设置 Spring 框架之前在计算机上设置 JDK、Tomcat 和 Eclipse -

## 第 1 步 - 设置 Java 开发工具包 (JDK)

Java SE 可供免费下载。要下载，请[单击此处](https://www.oracle.com/in/java/technologies/javase-jdk11-downloads.html)，请下载与您的操作系统兼容的版本。

按照说明下载 Java，然后运行**​​.exe**以在您的计算机上安装 Java。在计算机上安装 Java 后，您需要设置环境变量以指向正确的安装目录。

### 设置 Windows 2000/XP 的路径

假设您已将 Java 安装在 c:\Program Files\java\jdk 目录中 -

*   右键单击“我的电脑”并选择“属性”。

*   单击“高级”选项卡下的“环境变量”按钮。

*   现在，编辑“Path”变量并在其末尾添加 Java 可执行文件目录的路径。例如，如果路径当前设置为**C:\Windows\System32**，则按以下方式编辑它

```
C:\Windows\System32;c:\Program Files\java\jdk\bin

```

### 设置Windows 95/98/ME的路径

假设您已将 Java 安装在 c:\Program Files\java\jdk 目录中 -

*   编辑“C:\autoexec.bat”文件并在末尾添加以下行 -

```
SET PATH=%PATH%;C:\Program Files\java\jdk\bin

```

### 设置 Linux、UNIX、Solaris、FreeBSD 的路径

应将环境变量 PATH 设置为指向 Java 二进制文件的安装位置。如果您在执行此操作时遇到问题，请参阅您的 shell 文档。

**例如，如果您使用 bash 作为 shell，那么您可以在.bashrc**末尾添加以下行-

```
export PATH=/path/to/java:$PATH'

```

或者，如果您使用集成开发环境 (IDE)，如 Borland JBuilder、Eclipse、IntelliJ IDEA 或 Sun ONE Studio，则必须编译并运行一个简单的程序来确认 IDE 知道您安装了 Java 的位置。否则，您将必须按照 IDE 文档中的规定进行正确的设置。

## 第 2 步 - 设置 Eclipse IDE

本教程中的所有示例都是使用 Eclipse IDE 编写的。因此，我们建议您应该在计算机上安装最新版本的 Eclipse。

[要安装 Eclipse IDE，请从www.eclipse.org/downloads](https://www.eclipse.org/downloads/)下载最新的 Eclipse 二进制文件。下载安装后，将二进制发行版解压到一个方便的位置。例如，在 Windows 上的 C:\eclipse 中，或在 Linux/Unix 上的 /usr/local/eclipse 中，最后适当地设置 PATH 变量。

Eclipse 可以通过在 Windows 机器上执行以下命令来启动，或者只需双击 eclipse.exe

```
%C:\eclipse\eclipse.exe 

```

可以通过在 Unix（Solaris、Linux 等）机器上执行以下命令来启动 Eclipse -

```
$/usr/local/eclipse/eclipse

```

## 第 3 步 - 设置 m2eclipse

M2Eclipse 是 Eclipse 插件，它将 Apache Maven 集成到 Eclipse IDE 中非常有用。我们在本教程中使用 Maven 来构建 Spring Boot 项目，示例使用 m2eclipse 在 Eclipse 中运行。

使用 Eclipse IDE 中的“安装新软件”对话框安装最新的 M2Eclipse 版本，并将其指向此 p2 存储库：[https ://download.eclipse.org/technology/m2e/releases/latest/](https://download.eclipse.org/technology/m2e/releases/latest/)

## 第 4 步 - 设置 Spring Boot 项目

现在，如果一切正常，那么您可以继续设置 Spring Boot。以下是在您的计算机上下载并安装 Spring Boot 项目的简单步骤。

*   转到 spring Initializr 链接来创建 spring boot 项目，[https://start.spring.io/](https://start.spring.io/)。

*   选择项目作为**Maven Project**。

*   选择语言为**Java**。

*   选择 Spring Boot 版本为**2.5.3**。

*   将项目元数据 - 组设置为**com.tutorialspoint**，工件设置为**springboot-h2**，名称设置为**springboot-h2**，描述设置**为 Spring Boot 和 H2 数据库的演示项目**，包名称设置为**com.tutorialspoint.springboot-h2**。

*   选择包装为**Jar**。

*   选择 java 作为**11**。

*   添加**Spring Web、Spring Data JPA、H2 Database 和 Spring Boot DevTools**等依赖项。

现在单击“生成”按钮生成项目结构。

![春季初始化](img/6102ec5bf1c404ae15d2b7714645dc58.png)

下载基于maven的spring boot项目后，将maven项目导入到eclipse中，其余的eclipse将处理。它将下载 Maven 依赖项并构建项目，为进一步开发做好准备。

## 步骤 5 - 用于 REST API 测试的 POSTMAN

POSTMAN 是测试基于 REST 的 API 的有用工具。[要安装 POSTMAN，请从www.postman.com/downloads/](https://www.postman.com/downloads/)下载最新的 POSTMAN 二进制文件。下载可安装程序后，请按照说明进行安装和使用。

# Spring Boot 和 H2 - 项目设置

与上一章[环境设置](/spring_boot_h2/spring_boot_h2_environment.htm)一样，我们在 eclipse 中导入了生成的 spring boot 项目。**现在让我们在src/main/java**文件夹中创建以下结构。

![项目结构](img/6806cf8165a7363b427db9cedbbabab8.png)

*   **com.tutorialspoint.controller.EmployeeController** - 基于 REST 的控制器，用于实现基于 REST 的 API。

*   **com.tutorialspoint.entity.Employee** - 表示数据库中相应表的实体类。

*   **com.tutorialspoint.repository.EmployeeRepository** - 用于在数据库上实现 CRUD 操作的存储库接口。

*   **com.tutorialspoint.service.EmployeeService** - 通过存储库功能实现业务操作的服务类。

*   **com.tutorialspoint.springbooth2.SprintBootH2Application** - Spring Boot 应用程序类。

SprintBootH2Application 类已经存在。我们需要创建上述包以及相关的类和接口，如下所示 -

## 实体-Entity.java

以下是 Employee 的默认代码。它代表一个包含 id、name、age 和 email 列的 Employee 表。

```
package com.tutorialspoint.entity;
import javax.persistence.Column;
import javax.persistence.Entity;
import javax.persistence.Id;
import javax.persistence.Table;
@Entity
@Table
public class Employee {
   @Id
   @Column
   private int id;
   @Column
   private String name;
   @Column
   private int age;
   @Column
   private String email;
   public int getId() {
      return id;
   }
   public void setId(int id) {
      this.id = id;
   }
   public String getName() {
      return name;
   }
   public void setName(String name) {
      this.name = name;
   }
   public int getAge() {
      return age;
   }
   public void setAge(int age) {
      this.age = age;
   }
   public String getEmail() {
      return email;
   }
   public void setEmail(String email) {
      this.email = email;
   }
}

```

## 存储库-EmployeeRepository.java

以下是 Repository 对上述实体 Employee 实现 CRUD 操作的默认代码。

```
package com.tutorialspoint.repository;
import org.springframework.data.repository.CrudRepository;
import org.springframework.stereotype.Repository;
import com.tutorialspoint.entity.Employee;
@Repository
public interface EmployeeRepository extends CrudRepository<Employee, Integer>  {
}

```

## 服务-EmployeeService.java

以下是Service默认实现对repository函数操作的代码。

```
package com.tutorialspoint.service;
import java.util.ArrayList;
import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.repository.EmployeeRepository;
@Service
public class EmployeeService {
   @Autowired
   EmployeeRepository repository;
   public Employee getEmployeeById(int id) {
      return null;
   }
   public List<Employee> getAllEmployees(){
      return null;
   }
   public void saveOrUpdate(Employee employee) {
   }
   public void deleteEmployeeById(int id) {
   }
}

```

## 控制器 - EmployeeController.java

以下是Controller实现REST API的默认代码。

```
package com.tutorialspoint.controller;
import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.service.EmployeeService;
@RestController
@RequestMapping(path = "/emp")
public class EmployeeController {
   @Autowired
   EmployeeService employeeService;
   @GetMapping("/employees")
   public List<Employee> getAllEmployees(){
      return null;
   }
   @GetMapping("/employee/{id}")
   public Employee getEmployee(@PathVariable("id") int id) {
      return null;;
   }
   @DeleteMapping("/employee/{id}")
   public void deleteEmployee(@PathVariable("id") int id) {
   }
   @PostMapping("/employee")
   public void addEmployee(@RequestBody Employee employee) {
   }
   @PutMapping("/employee")
   public void updateEmployee(@RequestBody Employee employee) {
   }	
}

```

## 应用程序 - SprintBootH2Application.java

以下是应用程序使用上述类的更新代码。

```
package com.tutorialspoint.sprintbooth2;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.domain.EntityScan;
import org.springframework.context.annotation.ComponentScan;
import org.springframework.data.jpa.repository.config.EnableJpaRepositories;
@ComponentScan({"com.tutorialspoint.controller","com.tutorialspoint.service"})
@EntityScan("com.tutorialspoint.entity")
@EnableJpaRepositories("com.tutorialspoint.repository")
@SpringBootApplication
public class SprintBootH2Application {
   public static void main(String[] args) {
      SpringApplication.run(SprintBootH2Application.class, args);
   }
}

```

## 运行/调试配置

在 Eclipse 中创建以下**Maven 配置**，以运行目标为**spring-boot:run 的**springboot 应用程序。此配置将有助于运行 REST API，我们可以使用 POSTMAN 测试它们。

![Maven 配置](img/4b37c3d51336139e57aeebf5d5c2dc5a.png)

# Spring Boot 和 H2 - REST API

与上一章[应用程序设置](/spring_boot_h2/spring_boot_h2_project_setup.htm)一样，我们已经在 Spring Boot 项目中创建了所需的文件。现在在 POSTMAN 中创建以下集合来测试 REST API。

![邮递员结构](img/93a3e39f277fea26ea6193f4b0e6ace2.png)

*   **GET 获取所有员工**- 返回所有员工的 GET 请求。

*   **POST 添加员工**- 创建员工的 POST 请求。

*   **PUT 更新员工**- 更新现有员工的 PUT 请求。

*   **GET An Employee** - 获取通过其 ID 标识的员工的 GET 请求。

*   **删除员工**- 删除由其 id 标识的员工的删除请求。

## 获取所有员工

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **GET**

*   URL - **http://localhost:8080/emp/employees**

## 添加员工

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **POST**

*   URL - **http://localhost:8080/emp/employee**

*   BODY -**员工 JSON**

```
{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie@gmail.com"  
}   

```

## 更新员工

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **PUT**

*   URL - **http://localhost:8080/emp/employee**

*   BODY -**员工 JSON**

```
{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie.roberts@gmail.com"  
}   

```

## 获取员工

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **GET**

*   URL - **http://localhost:8080/emp/employee/1** - 其中 1 是员工 ID

## 删除员工

在 POSTMAN 中设置以下参数。

*   HTTP 方法 -**删除**

*   URL - **http://localhost:8080/emp/employee/1** - 其中 1 是员工 ID

# Spring Boot 和 H2 - 控制台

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

# Spring Boot & H2 - 添加记录

现在让我们更新到目前为止创建的项目以准备完整的添加记录 API 并测试它。

## 更新服务

```
// Use repository.save() to persist Employee entity in database
public void saveOrUpdate(Employee employee) {
   repository.save(employee);
}

```

*员工服务*

```
package com.tutorialspoint.service;
import java.util.ArrayList;
import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.repository.EmployeeRepository;
@Service
public class EmployeeService {
   @Autowired
   EmployeeRepository repository;
   public Employee getEmployeeById(int id) {
      return null;
   }
   public List<Employee> getAllEmployees(){
      return null;
   }
   public void saveOrUpdate(Employee employee) {
      repository.save(employee);
   }
   public void deleteEmployeeById(int id) {
   }
}

```

## 更新控制器

```
// Use service.saveOrUpdate() to persist Employee entity in database
@PostMapping("/employee")
public void addEmployee(@RequestBody Employee employee) {
   employeeService.saveOrUpdate(employee);   
}

```

*员工控制器*

```
package com.tutorialspoint.controller;
import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.service.EmployeeService;
@RestController
@RequestMapping(path = "/emp")
public class EmployeeController {
   @Autowired
   EmployeeService employeeService;
   @GetMapping("/employees")
   public List<Employee> getAllEmployees(){
      return null;
   }
   @GetMapping("/employee/{id}")
   public Employee getEmployee(@PathVariable("id") int id) {
      return null;;
   }
   @DeleteMapping("/employee/{id}")
   public void deleteEmployee(@PathVariable("id") int id) {
   }
   @PostMapping("/employee")
   public void addEmployee(@RequestBody Employee employee) {
      employeeService.saveOrUpdate(employee);   
   }
   @PutMapping("/employee")
   public void updateEmployee(@RequestBody Employee employee) {
   }	
}

```

## 运行应用程序

在 eclipse 中，运行应用程序设置期间准备的**员工应用**[程序配置](/spring_boot_h2/spring_boot_h2_project_setup.htm)

Eclipse 控制台将显示类似的输出。

```
[INFO] Scanning for projects...
...
2021-07-24 20:51:14.823  INFO 9760 --- [  restartedMain] c.t.s.SprintBootH2Application
: Started SprintBootH2Application in 7.353 seconds (JVM running for 8.397)

```

服务器启动并运行后，使用 Postman 发出 POST 请求 -

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **POST**

*   URL - **http://localhost:8080/emp/employee**

*   BODY -**员工 JSON**

```
{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie@gmail.com"  
}   

```

单击发送按钮并检查响应状态是否正常。现在打开 H2-Console 并使用以下查询验证插入的记录 -

```
Select * from Employee;

```

它应该显示以下结果 -

```
ID    AGE    EMAIL              NAME  
1     35   julie@gmail.com      Julie

```

# Spring Boot & H2 - 获取记录

现在让我们更新到目前为止创建的项目以准备完整的获取记录 API 并测试它。

## 更新服务

```
// Use repository.findById() to get Employee entity by Id
public Employee getEmployeeById(int id) {
   return repository.findById(id).get();
}

```

*员工服务*

```
package com.tutorialspoint.service;
import java.util.ArrayList;
import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.repository.EmployeeRepository;
@Service
public class EmployeeService {
   @Autowired
   EmployeeRepository repository;
   public Employee getEmployeeById(int id) {
      return repository.findById(id).get();
   }
   public List<Employee> getAllEmployees(){
      return null;
   }
   public void saveOrUpdate(Employee employee) {
      repository.save(employee);
   }
   public void deleteEmployeeById(int id) {
   }
}

```

## 更新控制器

```
// Use service.getEmployeeById() to get Employee entity from database
@GetMapping("/employee/{id}")
public Employee getEmployee(@PathVariable("id") int id) {
   return employeeService.getEmployeeById(id);
}

```

*员工控制器*

```
package com.tutorialspoint.controller;
import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.service.EmployeeService;
@RestController
@RequestMapping(path = "/emp")
public class EmployeeController {
   @Autowired
   EmployeeService employeeService;
   @GetMapping("/employees")
   public List<Employee> getAllEmployees(){
      return null;
   }
   @GetMapping("/employee/{id}")
   public Employee getEmployee(@PathVariable("id") int id) {
      return employeeService.getEmployeeById(id);
   }
   @DeleteMapping("/employee/{id}")
   public void deleteEmployee(@PathVariable("id") int id) {
   }
   @PostMapping("/employee")
   public void addEmployee(@RequestBody Employee employee) {
      employeeService.saveOrUpdate(employee);   
   }
   @PutMapping("/employee")
   public void updateEmployee(@RequestBody Employee employee) {
   }	
}

```

## 运行应用程序

在 eclipse 中，运行应用程序设置期间准备的**员工应用**[程序配置](/spring_boot_h2/spring_boot_h2_project_setup.htm)

Eclipse 控制台将显示类似的输出。

```
[INFO] Scanning for projects...
...
2021-07-24 20:51:14.823  INFO 9760 --- [  restartedMain] c.t.s.SprintBootH2Application
: Started SprintBootH2Application in 7.353 seconds (JVM running for 8.397)

```

服务器启动并运行后，首先使用 Postman 发出 POST 请求来添加记录。

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **POST**

*   URL - **http://localhost:8080/emp/employee**

*   BODY -**员工 JSON**

```
{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie@gmail.com"  
}   

```

单击发送按钮并检查响应状态是否正常。现在发出 GET 请求来获取该记录。

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **GET**

*   URL - **http://localhost:8080/emp/employee/1**

单击发送按钮并验证响应。

```
{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie@gmail.com"  
}   

```

# Spring Boot & H2 - 获取所有记录

现在让我们更新到目前为止创建的项目以准备完整的获取所有记录 API 并测试它。

## 更新服务

```
// Use repository.findAll() to get all Employee records
public List<Employee> getAllEmployees(){
   List<Employee> employees = new ArrayList<Employee>();
   repository.findAll().forEach(employee -> employees.add(employee));
   return employees;
}

```

*员工服务*

```
package com.tutorialspoint.service;
import java.util.ArrayList;
import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.repository.EmployeeRepository;
@Service
public class EmployeeService {
   @Autowired
   EmployeeRepository repository;
   public Employee getEmployeeById(int id) {
      return repository.findById(id).get();
   }
   public List<Employee> getAllEmployees(){
      List<Employee> employees = new ArrayList<Employee>();
      repository.findAll().forEach(employee -> employees.add(employee));
      return employees;
   }
   public void saveOrUpdate(Employee employee) {
      repository.save(employee);
   }
   public void deleteEmployeeById(int id) {
   }
}

```

## 更新控制器

```
// Use service.getAllEmployees() to get a list of employees from database
@GetMapping("/employees")
public List<Employee> getAllEmployees(){
   return employeeService.getAllEmployees();
}

```

*员工控制器*

```
package com.tutorialspoint.controller;
import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.service.EmployeeService;
@RestController
@RequestMapping(path = "/emp")
public class EmployeeController {
   @Autowired
   EmployeeService employeeService;
   @GetMapping("/employees")
   public List<Employee> getAllEmployees(){
      return employeeService.getAllEmployees();
   }
   @GetMapping("/employee/{id}")
   public Employee getEmployee(@PathVariable("id") int id) {
      return employeeService.getEmployeeById(id);
   }
   @DeleteMapping("/employee/{id}")
   public void deleteEmployee(@PathVariable("id") int id) {
   }
   @PostMapping("/employee")
   public void addEmployee(@RequestBody Employee employee) {
      employeeService.saveOrUpdate(employee);   
   }
   @PutMapping("/employee")
   public void updateEmployee(@RequestBody Employee employee) {
   }	
}

```

## 运行应用程序

在 eclipse 中，运行应用程序设置期间准备的**员工应用**[程序配置](/spring_boot_h2/spring_boot_h2_project_setup.htm)

Eclipse 控制台将显示类似的输出。

```
[INFO] Scanning for projects...
...
2021-07-24 20:51:14.823  INFO 9760 --- [  restartedMain] c.t.s.SprintBootH2Application
: Started SprintBootH2Application in 7.353 seconds (JVM running for 8.397)

```

服务器启动并运行后，首先使用 Postman 发出 POST 请求来添加记录。

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **POST**

*   URL - **http://localhost:8080/emp/employee**

*   BODY -**员工 JSON**

```
{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie@gmail.com"  
}   

```

单击发送按钮并检查响应状态是否正常。现在发出 GET 请求来获取所有记录。

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **GET**

*   URL - **http://localhost:8080/emp/employees**

单击发送按钮并验证响应。

```
[{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie@gmail.com"  
}]   

```

# Spring Boot & H2 - 更新记录

现在让我们更新到目前为止创建的项目，以准备完整的更新记录 API 并对其进行测试。

## 更新控制器

```
// Use service.saveOrUpdate() to update an employee record
@PutMapping("/employee")
public void updateEmployee(@RequestBody Employee employee) {
   employeeService.saveOrUpdate(employee);
}	

```

*员工控制器*

```
package com.tutorialspoint.controller;
import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.service.EmployeeService;
@RestController
@RequestMapping(path = "/emp")
public class EmployeeController {
   @Autowired
   EmployeeService employeeService;
   @GetMapping("/employees")
   public List<Employee> getAllEmployees(){
      return employeeService.getAllEmployees();
   }
   @GetMapping("/employee/{id}")
   public Employee getEmployee(@PathVariable("id") int id) {
      return employeeService.getEmployeeById(id);
   }
   @DeleteMapping("/employee/{id}")
   public void deleteEmployee(@PathVariable("id") int id) {
      employeeService.deleteEmployeeById(id);
   }
   @PostMapping("/employee")
   public void addEmployee(@RequestBody Employee employee) {
      employeeService.saveOrUpdate(employee);   
   }
   @PutMapping("/employee")
   public void updateEmployee(@RequestBody Employee employee) {
      employeeService.saveOrUpdate(employee);
   }	
}

```

## 运行应用程序

在 eclipse 中，运行应用程序设置期间准备的**员工应用**[程序配置](/spring_boot_h2/spring_boot_h2_project_setup.htm)

Eclipse 控制台将显示类似的输出。

```
[INFO] Scanning for projects...
...
2021-07-24 20:51:14.823  INFO 9760 --- [  restartedMain] c.t.s.SprintBootH2Application
: Started SprintBootH2Application in 7.353 seconds (JVM running for 8.397)

```

服务器启动并运行后，首先使用 Postman 发出 POST 请求来添加记录。

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **POST**

*   URL - **http://localhost:8080/emp/employee**

*   BODY -**员工 JSON**

```
{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie@gmail.com"  
}   

```

单击发送按钮并检查响应状态是否正常。

现在发出 Put 请求来更新该记录。

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **PUT**

*   URL - **http://localhost:8080/emp/employee**

*   BODY -**员工 JSON**

```
{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie.roberts@gmail.com"  
}   

```

单击发送按钮并验证响应状态是否正常。

现在发出 GET 请求来获取所有记录。

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **GET**

*   URL - **http://localhost:8080/emp/employees**

单击发送按钮并验证响应。

```
[{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie.roberts@gmail.com"  
}]   

```

# Spring Boot & H2 - 删除记录

现在让我们更新到目前为止创建的项目，以准备一个完整的删除记录 API 并测试它。

## 更新服务

```
// Use repository.deleteById() to delete an Employee record
public void deleteEmployeeById(int id) {
   repository.deleteById(id);
}

```

*员工服务*

```
package com.tutorialspoint.service;
import java.util.ArrayList;
import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.repository.EmployeeRepository;
@Service
public class EmployeeService {
   @Autowired
   EmployeeRepository repository;
   public Employee getEmployeeById(int id) {
      return repository.findById(id).get();
   }
   public List<Employee> getAllEmployees(){
      List<Employee> employees = new ArrayList<Employee>();
      repository.findAll().forEach(employee -> employees.add(employee));
      return employees;
   }
   public void saveOrUpdate(Employee employee) {
      repository.save(employee);
   }
   public void deleteEmployeeById(int id) {
      repository.deleteById(id);
   }
}

```

## 更新控制器

```
// Use service.deleteEmployeeById() to delete an employee by id
@DeleteMapping("/employee/{id}")
public void deleteEmployee(@PathVariable("id") int id) {
   employeeService.deleteEmployeeById(id);
}

```

*员工控制器*

```
package com.tutorialspoint.controller;
import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.service.EmployeeService;
@RestController
@RequestMapping(path = "/emp")
public class EmployeeController {
   @Autowired
   EmployeeService employeeService;
   @GetMapping("/employees")
   public List<Employee> getAllEmployees(){
      return employeeService.getAllEmployees();
   }
   @GetMapping("/employee/{id}")
   public Employee getEmployee(@PathVariable("id") int id) {
      return employeeService.getEmployeeById(id);
   }
   @DeleteMapping("/employee/{id}")
   public void deleteEmployee(@PathVariable("id") int id) {
      employeeService.deleteEmployeeById(id);
   }
   @PostMapping("/employee")
   public void addEmployee(@RequestBody Employee employee) {
      employeeService.saveOrUpdate(employee);   
   }
   @PutMapping("/employee")
   public void updateEmployee(@RequestBody Employee employee) {
   }	
}

```

## 运行应用程序

在 eclipse 中，运行应用程序设置期间准备的**员工应用**[程序配置](/spring_boot_h2/spring_boot_h2_project_setup.htm)

Eclipse 控制台将显示类似的输出。

```
[INFO] Scanning for projects...
...
2021-07-24 20:51:14.823  INFO 9760 --- [  restartedMain] c.t.s.SprintBootH2Application
: Started SprintBootH2Application in 7.353 seconds (JVM running for 8.397)

```

服务器启动并运行后，首先使用 Postman 发出 POST 请求来添加记录。

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **POST**

*   URL - **http://localhost:8080/emp/employee**

*   BODY -**员工 JSON**

```
{  
   "id": "1",  
   "age": "35",  
   "name": "Julie",  
   "email": "julie@gmail.com"  
}   

```

单击发送按钮并检查响应状态是否正常。

现在发出删除请求来删除该记录。

在 POSTMAN 中设置以下参数。

*   HTTP 方法 -**删除**

*   URL - **http://localhost:8080/emp/employee/1**

单击发送按钮并验证响应状态是否正常。

现在发出 GET 请求来获取所有记录。

在 POSTMAN 中设置以下参数。

*   HTTP 方法 - **GET**

*   URL - **http://localhost:8080/emp/employees**

单击发送按钮并验证响应。

```
[]

```

# Spring Boot & H2 - 单元测试控制器

与前一章一样，我们已经完成了 REST API。**现在让我们在src/main/test**文件夹中创建以下结构。

![测试结构](img/83f348441e1533651ad7100863495d55.png)

*   **com.tutorialspoint.controller.EmployeeControllerTest** - 一个单元测试器类，用于对 EmployeeController 的所有方法进行单元测试。

*   **com.tutorialspoint.repository.EmployeeRepositoryTest** - 一个单元测试器类，用于对 EmployeeRepository 的所有方法进行单元测试。

*   **com.tutorialspoint.service.EmployeeServiceTest** - 一个单元测试器类，用于对 EmployeeService 的所有方法进行单元测试。

SprintBootH2ApplicationTests 类已经存在。我们需要创建上面的包和相关的类。

## 员工控制器测试

要测试 REST 控制器，我们需要以下注释和类 -

*   **@ExtendWith(SpringExtension.class)** - 使用 SpringExtension 类标记要作为测试用例运行的类。

*   **@SpringBootTest(classes = SprintBootH2Application.class)** - 配置 Spring Boot 应用程序。

*   **@AutoConfigureMockMvc** - 自动配置 MockMVC 来模拟 HTTP 请求和响应。

*   **@Autowired私有MockMvc mvc；**− 测试中使用的 MockMvc 对象。

*   **@MockBean private EmployeeController EmployeeController** - 要测试的 EmployeeController 模拟对象。

以下是EmployeeControllerTest的完整代码。

```
package com.tutorialspoint.controller;
import static org.hamcrest.core.Is.is;
import static org.mockito.BDDMockito.given;
import static org.mockito.Mockito.doNothing;
import static org.springframework.http.MediaType.APPLICATION_JSON;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.delete;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.put;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.test.context.junit.jupiter.SpringExtension;
import org.springframework.test.web.servlet.MockMvc;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.sprintbooth2.SprintBootH2Application;
@ExtendWith(SpringExtension.class)
@SpringBootTest(classes = SprintBootH2Application.class)
@AutoConfigureMockMvc
public class EmployeeControllerTest {
   @Autowired
   private MockMvc mvc;
   @MockBean
   private EmployeeController employeeController;
   @Test
   public void testGetAllEmployees() throws Exception {
      Employee employee = getEmployee();
      List<Employee> employees = new ArrayList<>();
      employees.add(employee);
      given(employeeController.getAllEmployees()).willReturn(employees);
      mvc.perform(get("/emp/employees/").contentType(APPLICATION_JSON)).andExpect(status().isOk())
         .andExpect(jsonPath("$[0].name", is(employee.getName())));
   }
   @Test
   public void testGetEmployee() throws Exception {
      Employee employee = getEmployee();
      given(employeeController.getEmployee(1)).willReturn(employee);
      mvc.perform(get("/emp/employee/" + employee.getId()).contentType(APPLICATION_JSON)).andExpect(status().isOk())
         .andExpect(jsonPath("name", is(employee.getName())));
   }
   @Test
   public void testDeleteEmployee() throws Exception {
      Employee employee = getEmployee();
      doNothing().when(employeeController).deleteEmployee(1);
      mvc.perform(delete("/emp/employee/" + employee.getId()).contentType(APPLICATION_JSON))
         .andExpect(status().isOk()).andReturn();
   }
   @Test
   public void testAddEmployee() throws Exception {
      Employee employee = getEmployee();
      doNothing().when(employeeController).addEmployee(employee);
      mvc.perform(post("/emp/employee/").content(asJson(employee)).contentType(APPLICATION_JSON))
         .andExpect(status().isOk()).andReturn();
   }
   @Test
   public void testUpdateEmployee() throws Exception {
      Employee employee = getEmployee();
      doNothing().when(employeeController).updateEmployee(employee);
      mvc.perform(put("/emp/employee/").content(asJson(employee)).contentType(APPLICATION_JSON))
         .andExpect(status().isOk()).andReturn();
   }
   private Employee getEmployee() {
      Employee employee = new Employee();
      employee.setId(1);
      employee.setName("Mahesh");
      employee.setAge(30);
      employee.setEmail("mahesh@test.com");
      return employee;
   }
   private static String asJson(final Object obj) {
      try {
         return new ObjectMapper().writeValueAsString(obj);
      } catch (Exception e) {
         throw new RuntimeException(e);
      }
   }
}

```

## 运行测试用例。

在 eclipse 中右键单击该文件并选择**“运行 JUnit 测试”**并验证结果。

![控制器测试结果](img/a3f5ce705743ab5456b7a623c1c6d6ad.png)

# Spring Boot & H2 - 单元测试服务

要测试服务，我们需要以下注释和类 -

*   **@ExtendWith(SpringExtension.class)** - 使用 SpringExtension 类标记要作为测试用例运行的类。

*   **@SpringBootTest(classes = SprintBootH2Application.class)** - 配置 Spring Boot 应用程序。

*   **@MockBean private EmployeeService EmployeeService** - 要测试的 EmployeeService 模拟对象。

以下是EmployeeServiceTest的完整代码。

```
package com.tutorialspoint.service;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.BDDMockito.given;
import static org.mockito.Mockito.doNothing;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.test.context.junit.jupiter.SpringExtension;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.sprintbooth2.SprintBootH2Application;
@ExtendWith(SpringExtension.class)
@SpringBootTest(classes = SprintBootH2Application.class)
public class EmployeeServiceTest {
   @MockBean
   private EmployeeService employeeService;
   @Test
   public void testGetAllEmployees() throws Exception {
      Employee employee = getEmployee();
      List<Employee> employees = new ArrayList<>();
      employees.add(employee);
      given(employeeService.getAllEmployees()).willReturn(employees);
      List<Employee> result = employeeService.getAllEmployees();
      assertEquals(result.size(), 1);
   }
   @Test
   public void testGetEmployee() throws Exception {
      Employee employee = getEmployee();
      given(employeeService.getEmployeeById(1)).willReturn(employee);
      Employee result = employeeService.getEmployeeById(1);
      assertEquals(result.getId(), 1);	
   }
   @Test
   public void testDeleteEmployee() throws Exception {
      doNothing().when(employeeService).deleteEmployeeById(1);
      employeeService.deleteEmployeeById(1);
      assertTrue(true);
   }
   @Test
   public void testSaveOrUpdateEmployee() throws Exception {
      Employee employee = getEmployee();
      doNothing().when(employeeService).saveOrUpdate(employee);	
      employeeService.saveOrUpdate(employee);
      assertTrue(true);
   }
   private Employee getEmployee() {
      Employee employee = new Employee();
      employee.setId(1);
      employee.setName("Mahesh");
      employee.setAge(30);
      employee.setEmail("mahesh@test.com");
      return employee;
   }
}

```

## 运行测试用例。

在 eclipse 中右键单击该文件并选择**“运行 JUnit 测试”**并验证结果。

![服务测试结果](img/cf37d4118032e5766c8902db6e5925f2.png)

# Spring Boot 和 H2 - 单元测试存储库

要测试存储库，我们需要以下注释和类 -

*   **@ExtendWith(SpringExtension.class)** - 使用 SpringExtension 类标记要作为测试用例运行的类。

*   **@SpringBootTest(classes = SprintBootH2Application.class)** - 配置 Spring Boot 应用程序。

*   **@Transactional** - 标记存储库以执行 CRUD 操作。

*   **@Autowired private EmployeeRepository employeeRepository** - 要测试的 EmployeeRepository 对象。

以下是EmployeeRepositoryTest的完整代码。

```
package com.tutorialspoint.repository;
import static org.junit.jupiter.api.Assertions.assertEquals;
import java.util.ArrayList;
import java.util.List;
import javax.transaction.Transactional;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.context.junit.jupiter.SpringExtension;
import com.tutorialspoint.entity.Employee;
import com.tutorialspoint.sprintbooth2.SprintBootH2Application;
@ExtendWith(SpringExtension.class)
@Transactional
@SpringBootTest(classes = SprintBootH2Application.class)
public class EmployeeRepositoryTest {
   @Autowired
   private EmployeeRepository employeeRepository;
   @Test
   public void testFindById() {
      Employee employee = getEmployee();	     
      employeeRepository.save(employee);
      Employee result = employeeRepository.findById(employee.getId()).get();
      assertEquals(employee.getId(), result.getId());	     
   }
   @Test
   public void testFindAll() {
      Employee employee = getEmployee();
      employeeRepository.save(employee);
      List<Employee> result = new ArrayList<>();
      employeeRepository.findAll().forEach(e -> result.add(e));
      assertEquals(result.size(), 1);	     
   }
   @Test
   public void testSave() {
      Employee employee = getEmployee();
      employeeRepository.save(employee);
      Employee found = employeeRepository.findById(employee.getId()).get();
      assertEquals(employee.getId(), found.getId());	     
   }
   @Test
   public void testDeleteById() {
      Employee employee = getEmployee();
      employeeRepository.save(employee);
      employeeRepository.deleteById(employee.getId());
      List<Employee> result = new ArrayList<>();
      employeeRepository.findAll().forEach(e -> result.add(e));
      assertEquals(result.size(), 0);
   }
   private Employee getEmployee() {
      Employee employee = new Employee();
      employee.setId(1);
      employee.setName("Mahesh");
      employee.setAge(30);
      employee.setEmail("mahesh@test.com");
      return employee;
   }
}

```

## 运行测试用例。

在 eclipse 中右键单击该文件并选择**“运行 JUnit 测试”**并验证结果。

![存储库测试结果](img/effdf36bdc639051a7e9e09ae9e4c9c4.png)