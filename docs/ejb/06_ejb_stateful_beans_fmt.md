# EJB - 有状态 Bean

有状态会话 Bean 是企业 Bean 的一种，它保留与客户端的会话状态。有状态会话 Bean 根据其名称将关联的客户端状态保存在其实例变量中。EJB容器创建一个单独的有状态会话bean来处理客户端的每个请求。一旦请求范围结束，有状态会话 bean 就会被销毁。

## 创建有状态 EJB 的步骤

以下是创建有状态 EJB 所需的步骤 -

*   创建公开业务方法的远程/本地接口。
*   该接口将由 EJB 客户端应用程序使用。
*   如果 EJB 客户端与需要部署 EJB 会话 bean 的环境相同，请使用 `@Local` 注释。
*   如果EJB客户端处于需要部署EJB会话bean的不同环境中，请使用`@Remote`注释。
*   创建一个有状态会话bean，实现上述接口。
*   使用`@Stateful`注释来表示它是一个有状态的bean。EJB Container 在部署时通过读取此注解自动创建所需的相关配置或接口。

### 远程接口

```
import javax.ejb.Remote;

@Remote
public interface LibraryStatefulSessionBeanRemote {
   //add business method declarations
}
```

### 有状态EJB

```
@Stateful
public class LibraryStatefulSessionBean implements LibraryStatefulSessionBeanRemote {
   //implement business method 
}
```

## 应用示例

让我们创建一个测试 EJB 应用程序来测试有状态 EJB。

| 步 | 描述 |
| --- | --- |
| 1 | 按照*EJB - 创建应用程序章节中的说明，在`com.tutorialspoint.stateful`包下创建一个名为`EjbComponent`的项目。*您还可以使用本章中EJB - 创建应用*程序一章中创建的项目来了解有状态 EJB 概念。 |
| 2 | 按照*EJB - 创建应用*程序一章中的说明创建`LibraryStatefulSessionBean.java`和`LibraryStatefulSessionBeanRemote`。保持其余文件不变。 |
| 3 | 清理并构建应用程序，以确保业务逻辑按照要求运行。 |
| 4 | 最后，将应用程序以jar文件的形式部署在JBoss应用服务器上。如果 JBoss 应用服务器尚未启动，它将自动启动。 |
| 5 | *现在创建 EJB 客户端，这是一个基于控制台的应用程序，其方式与EJB - 创建应用程序一章中***创建客户端以访问 EJB**主题下所述的方式相同。 |

## EJB组件（EJB模块）

### LibraryStatefulSessionBeanRemote.java

```
package com.tutorialspoint.stateful;

import java.util.List;
import javax.ejb.Remote;

@Remote
public interface LibraryStatefulSessionBeanRemote {
   void addBook(String bookName);
   List getBooks();
}
```

### LibraryStatefulSessionBean.java

```
package com.tutorialspoint.stateful;

import java.util.ArrayList;
import java.util.List;
import javax.ejb.Stateful;

@Stateful
public class LibraryStatefulSessionBean implements LibraryStatefulSessionBeanRemote {

   List<String> bookShelf;    

   public LibraryStatefulSessionBean() {
      bookShelf = new ArrayList<String>();
   }

   public void addBook(String bookName) {
      bookShelf.add(bookName);
   }    

   public List<String> getBooks() {
      return bookShelf;
   }
}
```

*   在 JBOSS 上部署 `EjbComponent` 项目后，请注意 jboss 日志。
*   JBoss 已经自动为我们的会话 bean 创建了一个 JNDI 条目 - `LibraryStatefulSessionBean/remote`。
*   我们将使用此查找字符串来获取类型为`com.tutorialspoint.stateful.LibraryStatefulSessionBeanRemote`的远程业务对象。

### JBoss应用服务器日志输出

```
...
16:30:01,401 INFO  [JndiSessionRegistrarBase] Binding the following Entries in Global JNDI:
   LibraryStatefulSessionBean/remote - EJB3.x Default Remote Business Interface
   LibraryStatefulSessionBean/remote-com.tutorialspoint.stateful.LibraryStatefulSessionBeanRemote - EJB3.x Remote Business Interface
16:30:02,723 INFO  [SessionSpecContainer] Starting jboss.j2ee:jar=EjbComponent.jar,name=LibraryStatefulSessionBean,service=EJB3
16:30:02,723 INFO  [EJBContainer] STARTED EJB: com.tutorialspoint.stateful.LibraryStatefulSessionBeanRemote ejbName: LibraryStatefulSessionBean
16:30:02,731 INFO  [JndiSessionRegistrarBase] Binding the following Entries in Global JNDI:
   LibraryStatefulSessionBean/remote - EJB3.x Default Remote Business Interface
   LibraryStatefulSessionBean/remote-com.tutorialspoint.stateful.LibraryStatefulSessionBeanRemote - EJB3.x Remote Business Interface
...
```

## EJBTester（EJB 客户端）

### jndi.属性

```
java.naming.factory.initial = org.jnp.interfaces.NamingContextFactory
java.naming.factory.url.pkgs = org.jboss.naming:org.jnp.interfaces
java.naming.provider.url = localhost
```

*   这些属性用于初始化java命名服务的`InitialContext`对象。
*   `InitialContext` 对象将用于查找有状态会话 bean。

### EJBTester.java

```
package com.tutorialspoint.test;

import com.tutorialspoint.stateful.LibraryStatefulSessionBeanRemote;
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

      ejbTester.testStatelessEjb();
   }

   private void showGUI() {
      System.out.println("**********************");
      System.out.println("Welcome to Book Store");
      System.out.println("**********************");
      System.out.print("Options \n1\. Add Book\n2\. Exit \nEnter Choice: ");
   }

   private void testStatelessEjb() {

      try {
         int choice = 1; 

         LibraryStatefulSessionBeanRemote libraryBean =
         LibraryStatefulSessionBeanRemote)ctx.lookup("LibraryStatefulSessionBean/remote");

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
         LibraryStatefulSessionBeanRemote libraryBean1 = 
            (LibraryStatefulSessionBeanRemote)ctx.lookup("LibraryStatefulSessionBean/remote");
         List<String> booksList1 = libraryBean1.getBooks();
         System.out.println(
            "***Using second lookup to get library stateful object***");
         System.out.println(
            "Book(s) entered so far: " + booksList1.size());
         for (int i = 0; i < booksList1.size(); ++i) {
            System.out.println((i+1)+". " + booksList1.get(i));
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

`EJBTester` 执行以下任务 -

*   从 `jndi.properties` 加载属性并初始化 `InitialContext` 对象。
*   在 `testStatefulEjb()` 方法中，使用名称“LibraryStatefulSessionBean/remote”进行 jndi 查找，以获取远程业务对象（有状态 ejb）。
*   然后，向用户显示图书馆商店用户界面，并要求他/她输入选择。
*   如果用户输入 1，系统会询问书籍名称并使用有状态会话 bean `addBook()` 方法保存书籍。会话 Bean 将书存储在其实例变量中。
*   如果用户输入 2，系统将使用有状态会话 bean `getBooks()` 方法检索书籍并退出。
*   然后，使用名称“LibraryStatefulSessionBean/remote”进行另一个 jndi 查找，以再次获取远程业务对象（有状态 EJB），并完成书籍列表。

## 运行客户端访问EJB

在项目资源管理器中找到 `EJBTester.java`。右键单击 `EJBTester` 类并选择**运行文件**。

在 Netbeans 控制台中验证以下输出 -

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
1\. Learn Java
***Using second lookup to get library stateful object***
Book(s) entered so far: 0
BUILD SUCCESSFUL (total time: 13 seconds)
```

## 再次运行客户端访问EJB

在项目资源管理器中找到`EJBTester.java`。右键单击`EJBTester`类并选择`运行文件`。

在 Netbeans 控制台中验证以下输出。

```
run:
**********************
Welcome to Book Store
**********************
Options 
1\. Add Book
2\. Exit 
Enter Choice: 2
Book(s) entered so far: 0
***Using second lookup to get library stateful object***
Book(s) entered so far: 0
BUILD SUCCESSFUL (total time: 12 seconds)

```

*   上面显示的输出表明，对于每次查找，都会返回一个不同的有状态 EJB 实例。

*   有状态 EJB 对象仅保留单个会话的值。与第二轮一样，我们没有得到任何有价值的书籍。