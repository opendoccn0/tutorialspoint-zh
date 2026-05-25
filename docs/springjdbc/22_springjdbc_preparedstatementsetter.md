# ReadyStatementSetter 接口

* * *

org.springframework.jdbc.core.PreparedStatementSetter接口充当 JdbcTemplate 类使用的通用回调接口**。**该接口在 JdbcTemplate 类提供的PreparedStatement 上设置值，为使用相同SQL 的批量更新中的每一个更新设置值。

实现负责设置任何必要的参数。带有占位符的 SQL 已经提供。使用这个接口比PreparedStatementCreator更容易。JdbcTemplate将创建PreparedStatement，回调仅负责设置参数值。

## 接口声明

以下是 org.springframework.jdbc.core.PreparedStatementSetter 接口的声明 -

```
public interface PreparedStatementSetter

```

## 用法

*   **步骤 1** - 使用配置的数据源创建 JdbcTemplate 对象。

*   **步骤2** - 使用JdbcTemplate对象方法进行数据库操作，同时传递PreparedStatementSetter对象来替换查询中的占位符。

## 例子

以下示例将演示如何使用JdbcTemplate类和PreparedStatementSetter接口读取查询。我们将读取学生表中学生的可用记录。

## 句法

```
final String SQL = "select * from Student where id = ? ";
List <Student> students = jdbcTemplateObject.query(
   SQL, new PreparedStatementSetter() {

   public void setValues(PreparedStatement preparedStatement) throws SQLException {
      preparedStatement.setInt(1, id);
   }
},
new StudentMapper());

```

在哪里，

*   **SQL** - 选择查询来阅读学生。

*   **jdbcTemplateObject** - StudentJDBCTemplate 对象，用于从数据库读取学生对象。

*   **PreparedStatementSetter** - 用于在查询中设置参数的PreparedStatementSetter对象。

*   **StudentMapper** - StudentMapper 是一个 RowMapper 对象，用于将每个获取的记录映射到学生对象。

为了理解上述与 Spring JDBC 相关的概念，让我们编写一个选择查询的示例。为了编写我们的示例，我们需要准备一个可用的 Eclipse IDE，并使用以下步骤创建一个 Spring 应用程序。

| 步 | 描述 |
| 1 | [*更新在Spring JDBC - First Application*](/springjdbc/springjdbc_first_application.htm)章节下创建的项目*Student*。[](/springjdbc/springjdbc_first_application.htm) |
| 2 | 更新 bean 配置并运行应用程序，如下所述。 |

**以下是数据访问对象接口文件StudentDAO.java**的内容。

```
package com.tutorialspoint;

import java.util.List;
import javax.sql.DataSource;

public interface StudentDAO {
   /** 
      * This is the method to be used to initialize
      * database resources ie. connection.
   */
   public void setDataSource(DataSource ds);

   /** 
      * This is the method to be used to list down
      * a record from the Student table corresponding
      * to a passed student id.
   */
   public Student getStudent(Integer id);
}

```

**以下是Student.java**文件的内容。

```
package com.tutorialspoint;

public class Student {
   private Integer age;
   private String name;
   private Integer id;

   public void setAge(Integer age) {
      this.age = age;
   }
   public Integer getAge() {
      return age;
   }
   public void setName(String name) {
      this.name = name;
   }
   public String getName() {
      return name;
   }
   public void setId(Integer id) {
      this.id = id;
   }
   public Integer getId() {
      return id;
   }
}

```

**以下是StudentMapper.java**文件的内容。

```
package com.tutorialspoint;

import java.sql.ResultSet;
import java.sql.SQLException;
import org.springframework.jdbc.core.RowMapper;

public class StudentMapper implements RowMapper<Student> {
   public Student mapRow(ResultSet rs, int rowNum) throws SQLException {
      Student student = new Student();
      student.setId(rs.getInt("id"));
      student.setName(rs.getString("name"));
      student.setAge(rs.getInt("age"));
      return student;
   }
}

```

下面是定义DAO接口StudentDAO的实现类文件**StudentJDBCTemplate.java 。**

```
package com.tutorialspoint;

import java.util.List;
import javax.sql.DataSource;
import org.springframework.jdbc.core.JdbcTemplate;

public class StudentJDBCTemplate implements StudentDAO {
   private DataSource dataSource;
   private JdbcTemplate jdbcTemplateObject;

   public void setDataSource(DataSource dataSource) {
      this.dataSource = dataSource;
      this.jdbcTemplateObject = new JdbcTemplate(dataSource);
   }
   public Student getStudent(final Integer id) {
      final String SQL = "select * from Student where id = ? ";
      List <Student> students = jdbcTemplateObject.query(
         SQL, new PreparedStatementSetter() {
            public void setValues(PreparedStatement preparedStatement) throws SQLException {
               preparedStatement.setInt(1, id);
            }
         },
         new StudentMapper()
      );
      return students.get(0);
   }
}

```

**以下是MainApp.java**文件的内容。

```
package com.tutorialspoint;

import org.springframework.context.ApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;

public class MainApp {
   public static void main(String[] args) {
      ApplicationContext context = new ClassPathXmlApplicationContext("Beans.xml");
      StudentJDBCTemplate studentJDBCTemplate = (StudentJDBCTemplate)context.getBean("studentJDBCTemplate");
      Student student = studentJDBCTemplate.getStudent(1);
      System.out.print("ID : " + student.getId() );
      System.out.println(", Age : " + student.getAge()); 
   }
}

```

以下是配置文件**Beans.xml**。

```
<?xml version = "1.0" encoding = "UTF-8"?>
<beans xmlns = "http://www.springframework.org/schema/beans"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance" 
   xsi:schemaLocation = "http://www.springframework.org/schema/beans
   http://www.springframework.org/schema/beans/spring-beans-3.0.xsd ">

   <!-- Initialization for data source -->
   <bean id = "dataSource" 
      class = "org.springframework.jdbc.datasource.DriverManagerDataSource">
      <property name = "driverClassName" value = "com.mysql.cj.jdbc.Driver"/>
      <property name = "url" value = "jdbc:mysql://localhost:3306/TEST"/>
      <property name = "username" value = "root"/>
      <property name = "password" value = "admin"/>
   </bean>

   <!-- Definition for studentJDBCTemplate bean -->
   <bean id = "studentJDBCTemplate" 
      class = "com.tutorialspoint.StudentJDBCTemplate">
      <property name = "dataSource" ref = "dataSource" />    
   </bean>      
</beans>

```

创建完源文件和 bean 配置文件后，让我们运行该应用程序。如果您的应用程序一切正常，它将打印以下消息。

```
ID : 1, Age : 17

```