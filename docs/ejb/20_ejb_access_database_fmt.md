# EJB - 访问数据库

在EJB 3.0中，使用持久化机制来访问数据库，其中容器管理数据库相关操作。开发人员可以直接在EJB业务方法中使用JDBC API调用来访问数据库。

为了演示 EJB 中的数据库访问，我们需要执行以下任务：

*   **步骤 1** - 在数据库中创建一个表。
*   **步骤 2** - 创建一个有业务的无状态 EJB。
*   **步骤 3** - 更新无状态 EJB。添加通过实体管理器添加记录和从数据库获取记录的方法。
*   **步骤 4** - 基于控制台的应用程序客户端将访问无状态 EJB 以将数据保存在数据库中。

## 创建表

在默认数据库`postgres`中创建一个表`books`。

```sql
CREATE TABLE books (
   id     integer PRIMARY KEY,
   name   varchar(50)
);
```

## 创建模型类

```java
public class Book implements Serializable{

   private int id;
   private String name;

   public Book() {        
   }

   public int getId() {
      return id;
   }
   ...
}
```

## 创建无状态 EJB

```java
@Stateless
public class LibraryPersistentBean implements LibraryPersistentBeanRemote {

   public void addBook(Book book) {
     //persist book using jdbc calls
   }    

   public List<Book> getBooks() {        
     //get books using jdbc calls
   }
   ...
}
```

构建 EJB 模块后，我们需要一个客户端来访问无状态 bean，我们将在下一节中创建它。

## 应用示例

让我们创建一个测试 EJB 应用程序来测试 EJB 数据库访问机制。

| 步 | 描述 |
| --- | --- |
| 1 | 按照*EJB - 创建应用程序*一章中的说明，在`com.tutorialspoint.entity`包下创建一个名为`EjbComponent`的项目。您还可以使用本章中的“EJB - 创建应用程序”一章中创建的项目来了解 EJB 数据访问概念。 |
| 2 | 在`com.tutorialspoint.entity`包下创建`Book.java`并修改如下所示。 |
| 3 | 按照*EJB - 创建应用程序*一章中的说明创建`LibraryPersistentBean.java`和`LibraryPersistentBeanRemote`，并按如下所示修改它们。 |
| 4 | 清理并构建应用程序，以确保业务逻辑按照要求运行。 |
| 5 | 最后，将应用程序以jar文件的形式部署在JBoss应用服务器上。如果 JBoss 应用服务器尚未启动，它将自动启动。 |
| 6 | 现在创建 EJB 客户端，这是一个基于控制台的应用程序，其方式与*EJB - 创建应用程序*一章中**创建客户端以访问 EJB**主题下所述的方式相同。修改如下图所示。 |

## EJB组件（EJB模块）

### Book.java

```java
package com.tutorialspoint.entity;

import java.io.Serializable;

public class Book implements Serializable{

   private int id;
   private String name;

   public Book() {        
   }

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
}
```

### LibraryPersistentBeanRemote.java

```java
package com.tutorialspoint.stateless;

import com.tutorialspoint.entity.Book;
import java.util.List;
import javax.ejb.Remote;

@Remote
public interface LibraryPersistentBeanRemote {

   void addBook(Book bookName);

   List<Book> getBooks();

}
```

### LibraryPersistentBean.java

```java
package com.tutorialspoint.stateless;

import com.tutorialspoint.entity.Book;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.ArrayList;
import java.util.List;
import javax.ejb.Stateless;

@Stateless
public class LibraryPersistentBean implements LibraryPersistentBeanRemote {

   public LibraryPersistentBean() {
   }

   public void addBook(Book book) {
      Connection con = null;
      String url = "jdbc:postgresql://localhost:5432/postgres";
      String driver = "org.postgresql.driver";

      String userName = "sa";
      String password = "sa";
      List<Book> books = new ArrayList<Book>();
      try {

         Class.forName(driver).newInstance();
         con = DriverManager.getConnection(url , userName, password);

         PreparedStatement st = 
         con.prepareStatement("insert into book(name) values(?)");
         st.setString(1,book.getName());

         int result = st.executeUpdate();                

      } catch (SQLException ex) {
         ex.printStackTrace();
      } catch (InstantiationException ex) {
         ex.printStackTrace();
      } catch (IllegalAccessException ex) {
         ex.printStackTrace();
      } catch (ClassNotFoundException ex) {
         ex.printStackTrace();
      }    
   }    

   public List<Book> getBooks() {
      Connection con = null;
      String url = "jdbc:postgresql://localhost:5432/postgres";
      String driver = "org.postgresql.driver";

      String userName = "sa";
      String password = "sa";
      List<Book> books = new ArrayList<Book>();
      try {

         Class.forName(driver).newInstance();
         con = DriverManager.getConnection(url , userName, password);

         Statement st = con.createStatement();
         ResultSet rs = st.executeQuery("select * from book");

         Book book;
         while (rs.next()) {
            book = new Book();
            book.setId(rs.getInt(1));                 
            book.setName(rs.getString(2));
            books.add(book);
         }
      } catch (SQLException ex) {
         ex.printStackTrace();
      } catch (InstantiationException ex) {
         ex.printStackTrace();
      } catch (IllegalAccessException ex) {
         ex.printStackTrace();
      } catch (ClassNotFoundException ex) {
         ex.printStackTrace();
      }
      return books;
   }
}
```

*   在 JBOSS 上部署`EjbComponent`项目后，请注意 jboss 日志。
*   JBoss 已经自动为我们的会话 bean 创建了一个 JNDI 条目 - `LibraryPersistentBean/remote`。
*   我们将使用此查找字符串来获取类型为`com.tutorialspoint.stateless.LibraryPersistentBeanRemote`的远程业务对象。

### JBoss应用服务器日志输出

```
...
16:30:01,401 INFO  [JndiSessionRegistrarBase] Binding the following Entries in Global JNDI:
   LibraryPersistentBean/remote - EJB3.x Default Remote Business Interface
   LibraryPersistentBean/remote-com.tutorialspoint.stateless.LibraryPersistentBeanRemote - EJB3.x Remote Business Interface
16:30:02,723 INFO  [SessionSpecContainer] Starting jboss.j2ee:jar=EjbComponent.jar,name=LibraryPersistentBeanRemote,service=EJB3
16:30:02,723 INFO  [EJBContainer] STARTED EJB: com.tutorialspoint.stateless.LibraryPersistentBeanRemote ejbName: LibraryPersistentBean
16:30:02,731 INFO  [JndiSessionRegistrarBase] Binding the following Entries in Global JNDI:

   LibraryPersistentBean/remote - EJB3.x Default Remote Business Interface
   LibraryPersistentBean/remote-com.tutorialspoint.stateless.LibraryPersistentBeanRemote - EJB3.x Remote Business Interface
...
```

## EJBTester（EJB 客户端）

### jndi.属性

```
java.naming.factory.initial=org.jnp.interfaces.NamingContextFactory
java.naming.factory.url.pkgs=org.jboss.naming:org.jnp.interfaces
java.naming.provider.url=localhost
```

*   这些属性用于初始化`java`命名服务的`InitialContext`对象。
*   `InitialContext`对象将用于查找无状态会话 bean。

### EJBTester.java

```
package com.tutorialspoint.test;

import com.tutorialspoint.stateless.LibraryPersistentBeanRemote;
import java.io.BufferedReader;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.List;
import java.util.Properties;
import javax.naming.InitialContext;
import javax.naming.NamingException;

public class EJBTester {

   BufferedReader brConsoleReader = null; 
   Properties props;
   InitialContext ctx;
   {
      props = new Properties();
      try {
         props.load(new FileInputStream("jndi.properties"));
      } catch (IOException ex) {
         ex.printStackTrace();
      }
      try {
         ctx = new InitialContext(props);            
      } catch (NamingException ex) {
         ex.printStackTrace();
      }
      brConsoleReader = 
      new BufferedReader(new InputStreamReader(System.in));
   }

   public static void main(String[] args) {

      EJBTester ejbTester = new EJBTester();

      ejbTester.testEntityEjb();
   }

   private void showGUI() {
      System.out.println("**********************");
      System.out.println("Welcome to Book Store");
      System.out.println("**********************");
      System.out.print("Options \n1\. Add Book\n2\. Exit \nEnter Choice: ");
   }

   private void testEntityEjb() {

      try {
         int choice = 1; 

         LibraryPersistentBeanRemote libraryBean =
         LibraryPersistentBeanRemote)
         ctx.lookup("LibraryPersistentBean/remote");

         while (choice != 2) {
            String bookName;
            showGUI();
            String strChoice = brConsoleReader.readLine();
            choice = Integer.parseInt(strChoice);
            if (choice == 1) {
               System.out.print("Enter book name: ");
               bookName = brConsoleReader.readLine();
               Book book = new Book();
               book.setName(bookName);
               libraryBean.addBook(book);          
            } else if (choice == 2) {
               break;
            }
         }

         List<Book> booksList = libraryBean.getBooks();

         System.out.println("Book(s) entered so far: " + booksList.size());
         int i = 0;
         for (Book book:booksList) {
            System.out.println((i+1)+". " + book.getName());
            i++;
         }           
      } catch (Exception e) {
         System.out.println(e.getMessage());
         e.printStackTrace();
      }finally {
         try {
            if(brConsoleReader !=null) {
               brConsoleReader.close();
            }
         } catch (IOException ex) {
            System.out.println(ex.getMessage());
         }
      }
   }
}
```

`EJBTester`执行以下任务 -

*   从`jndi.properties`加载属性并初始化`InitialContext`对象。
*   在`testStatefulEjb()`方法中，使用名称“`LibraryStatelessSessionBean/remote`”完成`jndi`查找，以获取远程业务对象（有状态 EJB）。
*   然后，用户会看到一个图书馆商店用户界面，并要求他/她输入一个选择。
*   如果用户输入`1`，系统会询问书籍名称并使用无状态会话 bean`addBook()`方法保存书籍。`Session Bean`通过`EntityManager`调用将书籍保存在数据库中。
*   如果用户输入`2`，系统将使用无状态会话 bean`getBooks()`方法检索书籍并退出。
*   然后使用名称“`LibraryStatelessSessionBean/remote`”进行另一个`jndi`查找，以再次获取远程业务对象（有状态 EJB），并完成书籍列表。

## 运行客户端访问EJB

在项目资源管理器中找到`EJBTester.java`。右键单击`EJBTester`类并选择`运行文件`。

在`Netbeans`控制台中验证以下输出。

```
run:
**********************
Welcome to Book Store
**********************
Options 
1\. Add Book
2\. Exit 
Enter Choice: 1
Enter book name: Learn Java
**********************
Welcome to Book Store
**********************
Options 
1\. Add Book
2\. Exit 
Enter Choice: 2
Book(s) entered so far: 1
1\. learn java
BUILD SUCCESSFUL (total time: 15 seconds)
```