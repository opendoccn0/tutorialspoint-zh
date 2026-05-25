# Spring JDBC - RowMapper 接口

* * *

JdbcTemplate 使用 org.springframework.jdbc.core.RowMapper<T> 接口来逐行映射 ResultSet 的行**。**该接口的实现执行将每一行映射到结果对象的实际工作。如果抛出任何 SQLException，则调用 JdbcTemplate 将捕获并处理该异常。

## 接口声明

**以下是org.springframework.jdbc.core.RowMapper<T>**接口的声明-

```
public interface RowMapper<T>

```

## 用法

*   **步骤 1** - 使用配置的数据源创建 JdbcTemplate 对象。

*   **步骤 2** - 创建一个实现 RowMapper 接口的 StudentMapper 对象。

*   **步骤 3** - 使用 JdbcTemplate 对象方法在使用 StudentMapper 对象时进行数据库操作。

以下示例将演示如何使用 spring jdbc 读取查询。我们将使用 StudentMapper 对象将读取的记录从 Student 表映射到 Student 对象。

## 句法

```
String SQL = "select * from Student";
List <Student> students = jdbcTemplateObject.query(SQL, new StudentMapper());

```

在哪里

*   **SQL** - 读取查询以读取所有学生记录。

*   **jdbcTemplateObject** - StudentJDBCTemplate 对象，用于从数据库读取学生记录。

*   **StudentMapper** - StudentMapper 对象将学生记录映射到学生对象。

为了理解上述与 Spring JDBC 相关的概念，让我们编写一个示例，该示例将使用 StudentMapper 对象读取查询并映射结果。为了编写我们的示例，我们需要准备一个可用的 Eclipse IDE，并使用以下步骤创建一个 Spring 应用程序。

| 步 | 描述 |
| 1 | [*更新在Spring JDBC - First Application*](/springjdbc/springjdbc_first_application.htm)章节下创建的项目*Student*。[](/springjdbc/springjdbc_first_application.htm) |
| 2 | 更新 bean 配置并运行应用程序，如下所述。 |

以下是数据访问对象接口文件 StudentDao.java 的内容**。**

```
package com.tutorialspoint;

import java.util.List;
import javax.sql.DataSource;

public interface StudentDao {
   /** 
      * This is the method to be used to initialize
      * database resources ie. connection.
   */
   public void setDataSource(DataSource ds);

   /** 
      * This is the method to be used to list down
      * all the records from the Student table.
   */
   public List<Student> listStudents();   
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

public class StudentJDBCTemplate implements StudentDao {
   private DataSource dataSource;
   private JdbcTemplate jdbcTemplateObject;

   public void setDataSource(DataSource dataSource) {
      this.dataSource = dataSource;
      this.jdbcTemplateObject = new JdbcTemplate(dataSource);
   }
   public List<Student> listStudents() {
      String SQL = "select * from Student";
      List <Student> students = jdbcTemplateObject.query(SQL, new StudentMapper());
      return students;
   }
}

```

**以下是MainApp.java**文件的内容

```
package com.tutorialspoint;

import java.util.List
import org.springframework.context.ApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;
import com.tutorialspoint.StudentJDBCTemplate;

public class MainApp {
   public static void main(String[] args) {
      ApplicationContext context = new ClassPathXmlApplicationContext("Beans.xml");
      StudentJDBCTemplate studentJDBCTemplate = (StudentJDBCTemplate)context.getBean("studentJDBCTemplate");
      System.out.println("------Listing Multiple Records--------" );
      List<Student> students = studentJDBCTemplate.listStudents();

      for (Student record : students) {
         System.out.print("ID : " + record.getId() );
         System.out.print(", Name : " + record.getName() );
         System.out.println(", Age : " + record.getAge());
      }  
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
------Listing Multiple Records--------
ID : 1, Name : Zara, Age : 17
ID : 3, Name : Ayan, Age : 18

```