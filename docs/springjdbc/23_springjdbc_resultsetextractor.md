# Spring JDBC - ResultSetExtractor 接口

* * *

org.springframework.jdbc.core.ResultSetExtractor接口是 JdbcTemplate 的查询**方法**使用的回调接口。此接口的实现执行从 ResultSet 中提取结果的实际工作，但无需担心异常处理。

SQLExceptions 将由调用 JdbcTemplate 捕获并处理。该接口主要在 JDBC 框架本身内使用。RowMapper 通常是 ResultSet 处理的一种更简单的选择，它为每一行映射一个结果对象，而不是为整个 ResultSet 映射一个结果对象。

## 接口声明

以下是 org.springframework.jdbc.core.ResultSetExtractor 接口的声明 -

```
public interface ResultSetExtractor

```

## 用法

*   **步骤 1** - 使用配置的数据源创建 JdbcTemplate 对象。

*   **步骤 2** - 使用 JdbcTemplate 对象方法进行数据库操作，同时使用 ResultSetExtractor 解析结果集。

## 例子

以下示例将演示如何使用 JdbcTemplate 类和 ResultSetExtractor 接口读取查询。我们将读取学生表中学生的可用记录。

## 句法

```
public List<Student> listStudents() {
   String SQL = "select * from Student";
   List <Student> students = jdbcTemplateObject.query(
      SQL, new ResultSetExtractor<List<Student>>(){
         public List<Student> extractData(ResultSet rs) throws SQLException, DataAccessException {
            List<Student> list = new ArrayList<Student>();  
            while(rs.next()){  
               Student student = new Student();
               student.setId(rs.getInt("id"));
               student.setName(rs.getString("name"));
               student.setAge(rs.getInt("age"));
               student.setDescription(rs.getString("description"));
               student.setImage(rs.getBytes("image"));
               list.add(student);  
            }
            return list;  
         }
      }
   );
   return students;
}

```

在哪里，

*   **SQL** - 选择查询来阅读学生。

*   **jdbcTemplateObject** - StudentJDBCTemplate 对象，用于从数据库读取学生对象。

*   **ResultSetExtractor** - 用于解析结果集对象的 ResultSetExtractor 对象。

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

下面是定义DAO接口StudentDAO的实现类文件**StudentJDBCTemplate.java 。**

```
package com.tutorialspoint;

import java.util.List;
import java.util.ArrayList;
import javax.sql.DataSource;
import org.springframework.jdbc.core.JdbcTemplate;

public class StudentJDBCTemplate implements StudentDAO {
   private DataSource dataSource;
   private JdbcTemplate jdbcTemplateObject;

   public void setDataSource(DataSource dataSource) {
      this.dataSource = dataSource;
      this.jdbcTemplateObject = new JdbcTemplate(dataSource);
   }
   public List<Student> listStudents() {
      String SQL = "select * from Student";
      List <Student> students = jdbcTemplateObject.query(SQL, 
         new ResultSetExtractor<List<Student>>(){
         public List<Student> extractData(ResultSet rs) throws SQLException, DataAccessException {
            List<Student> list = new ArrayList<Student>();  
            while(rs.next()){  
               Student student = new Student();
               student.setId(rs.getInt("id"));
               student.setName(rs.getString("name"));
               student.setAge(rs.getInt("age"));
               student.setDescription(rs.getString("description"));
               student.setImage(rs.getBytes("image"));
               list.add(student);  
            }
            return list;  
         }    	  
      });
      return students;
   }
}

```

**以下是MainApp.java**文件的内容。

```
package com.tutorialspoint;

import java.util.List;
import org.springframework.context.ApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;

public class MainApp {
   public static void main(String[] args) {
      ApplicationContext context = new ClassPathXmlApplicationContext("Beans.xml");
      StudentJDBCTemplate studentJDBCTemplate = (StudentJDBCTemplate)context.getBean("studentJDBCTemplate");
      List<Student> students = studentJDBCTemplate.listStudents();

      for(Student student: students){
         System.out.print("ID : " + student.getId() );
         System.out.println(", Age : " + student.getAge()); 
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
ID : 1, Age : 17
ID : 3, Age : 18

```