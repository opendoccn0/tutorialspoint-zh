# Hibernate - 映射文件

* * *

对象/关系映射通常在 XML 文档中定义。该映射文件指示 Hibernate — 如何将定义的一个或多个类映射到数据库表？

尽管许多 Hibernate 用户选择手动编写 XML，但是仍然有许多工具可以生成映射文档。其中包括针对高级 Hibernate 用户的**XDoclet、Middlegen**和**AndroMDA 。**

让我们考虑一下之前定义的 POJO 类，其对象将保留在下一节中定义的表中。

```
public class Employee {
   private int id;
   private String firstName; 
   private String lastName;   
   private int salary;  

   public Employee() {}

   public Employee(String fname, String lname, int salary) {
      this.firstName = fname;
      this.lastName = lname;
      this.salary = salary;
   }

   public int getId() {
      return id;
   }

   public void setId( int id ) {
      this.id = id;
   }

   public String getFirstName() {
      return firstName;
   }

   public void setFirstName( String first_name ) {
      this.firstName = first_name;
   }

   public String getLastName() {
      return lastName;
   }

   public void setLastName( String last_name ) {
      this.lastName = last_name;
   }

   public int getSalary() {
      return salary;
   }

   public void setSalary( int salary ) {
      this.salary = salary;
   }
}

```

将有一个表对应于您愿意提供持久性的每个对象。考虑以上对象需要存储和检索到以下 RDBMS 表中 -

```
create table EMPLOYEE (
   id INT NOT NULL auto_increment,
   first_name VARCHAR(20) default NULL,
   last_name  VARCHAR(20) default NULL,
   salary     INT  default NULL,
   PRIMARY KEY (id)
);

```

基于以上两个实体，我们可以定义以下映射文件，该文件指示 Hibernate 如何将定义的一个或多个类映射到数据库表。

```
<?xml version = "1.0" encoding = "utf-8"?>
<!DOCTYPE hibernate-mapping PUBLIC 
"-//Hibernate/Hibernate Mapping DTD//EN"
"http://www.hibernate.org/dtd/hibernate-mapping-3.0.dtd"> 

<hibernate-mapping>
   <class name = "Employee" table = "EMPLOYEE">

      <meta attribute = "class-description">
         This class contains the employee detail. 
      </meta>

      <id name = "id" type = "int" column = "id">
         <generator class="native"/>
      </id>

      <property name = "firstName" column = "first_name" type = "string"/>
      <property name = "lastName" column = "last_name" type = "string"/>
      <property name = "salary" column = "salary" type = "int"/>

   </class>
</hibernate-mapping>

```

您应该将映射文档保存在格式为 <classname>.hbm.xml 的文件中。我们将映射文档保存在 Employee.hbm.xml 文件中。

让我们了解一下映射文件中使用的映射元素的一些细节 -

*   映射文档是一个以**<hibernate-mapping>**作为根元素的 XML 文档，其中包含所有**<class>**元素。

*   <class>元素用于定义从 Java 类到数据库表的特定映射**。**Java 类名使用class 元素的**name属性指定，数据库****表**名使用 table 属性指定。

*   **<meta>**元素是可选元素，可用于创建类描述。

*   <id>元素将类中的唯一 ID 属性映射到数据库表的主键**。****id元素的name**属性指的是类中的属性，**column**属性指的是数据库表中的列。type属性保存hibernate映射类型，该映射类型将从Java转换为SQL数据类型**。**

*   **id 元素中的<generator>**元素用于自动生成主键值。生成器元素的class属性设置为**native** ，让 hibernate可以根据底层数据库的功能选择**identity、sequence**或**hilo****算法来创建主键。**

*******   <property>元素用于将 Java 类属性映射到数据库表中的列**。**元素的name属性指的是类中的属性，**column属性指的是数据库表****中**的列。type属性保存hibernate映射类型，该映射类型将从Java转换为SQL数据类型**。******** 

 ******还有其他可用的属性和元素，这些属性和元素将在映射文档中使用，我会在讨论其他 Hibernate 相关主题时尝试尽可能多地介绍这些属性和元素。******