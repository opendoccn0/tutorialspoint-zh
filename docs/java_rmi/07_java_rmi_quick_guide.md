# Java RMI - 快速指南

* * *

# Java RMI - 简介

RMI 代表**远程方法调用**。它是一种允许驻留在一个系统 (JVM) 中的对象访问/调用在另一个 JVM 上运行的对象的机制。

RMI用于构建分布式应用程序；它提供Java程序之间的远程通信。**它在java.rmi**包中提供。

## RMI 应用程序的体系结构

在RMI应用程序中，我们编写两个程序，一个**服务器程序**（驻留在服务器上）和一个**客户端程序**（驻留在客户端上）。

*   在服务器程序内部，创建一个远程对象，并且该对象的引用可供客户端使用（使用注册表）。

*   客户端程序请求服务器上的远程对象并尝试调用其方法。

下图显示了 RMI 应用程序的体系结构。

![RMI架构](img/7da9572f5f2cce11b0c2f19fc001336f.png)

现在让我们讨论该架构的组件。

*   **传输层**- 该层连接客户端和服务器。它管理现有连接并建立新连接。

*   **存根**- 存根是客户端远程对象的表示（代理）。它驻留在客户端系统中；它充当客户端程序的网关。

*   **骨架**- 这是驻留在服务器端的对象。**存根**与此骨架通信以将请求传递到远程对象。

*   **RRL（远程引用层）** - 它是管理客户端对远程对象的引用的层。

## RMI 应用程序的工作

以下几点总结了 RMI 应用程序的工作原理 -

*   当客户端调用远程对象时，存根会接收该调用，并最终将此请求传递给 RRL。

*   当客户端RRL收到请求时，它会调用**remoteRef**对象的**invoke()**方法。它将请求传递给服务器端的 RRL。

***   服务器端的RRL将请求传递给Skeleton（服务器上的代理），Skeleton最终调用服务器上所需的对象。

    *   结果一路传回客户端。** 

 **## 编组和解组

每当客户端调用接受远程对象参数的方法时，参数都会在通过网络发送之前捆绑到消息中。这些参数可以是原始类型或对象。对于原始类型，参数被放在一起并附加一个标头。如果参数是对象，那么它们将被序列化。这个过程称为**编组**。

在服务器端，打包的参数被解绑，然后调用所需的方法。这个过程称为**解组**。

## RMI 注册表

RMI 注册表是放置所有服务器对象的名称空间。每次服务器创建一个对象时，它都会向 RMIregistry 注册该对象（使用**bind()**或**reBind()**方法）。它们是使用称为**“绑定名称”的**唯一名称进行注册的。

要调用远程对象，客户端需要该对象的引用。此时，客户端使用其绑定名称（使用**lookup()**方法）从注册表中获取对象。

下图解释了整个过程 -

![登记处](img/3f94ea037f8563708ca44c48f42633eb.png)

## RMI 的目标

以下是 RMI 的目标 -

*   尽量减少应用程序的复杂性。
*   为了保持类型安全。
*   分布式垃圾收集。
*   最小化使用本地对象和远程对象之间的差异。

# Java RMI 应用程序

要编写 RMI Java 应用程序，您必须遵循以下步骤 -

*   定义远程接口
*   开发实现类（远程对象）
*   开发服务器程序
*   开发客户端程序
*   编译应用程序
*   执行应用程序

## 定义远程接口

远程接口提供特定远程对象的所有方法的描述。客户端与此远程接口进行通信。

创建远程接口 -

*   创建一个扩展属于该包的预定义接口**Remote 的**接口。

*   在此接口中声明客户端可以调用的所有业务方法。

*   **由于远程调用时有可能出现网络问题，可能会出现名为RemoteException**的异常；丢它。

以下是远程接口的示例。这里我们定义了一个名为**Hello**的接口，它有一个名为**printMsg()**的方法。

```
import java.rmi.Remote; 
import java.rmi.RemoteException;  

// Creating Remote interface for our application 
public interface Hello extends Remote {  
   void printMsg() throws RemoteException;  
} 

```

## 开发实现类（远程对象）

我们需要实现在前面步骤中创建的远程接口。（我们可以单独写一个实现类，也可以直接让服务器程序实现这个接口。）

开发一个实现类 -

*   实现上一步中创建的接口。
*   提供远程接口的所有抽象方法的实现。

下面是一个实现类。在这里，我们创建了一个名为**ImplExample**的类，并实现了上一步中创建的**Hello**接口，并为此方法提供了打印消息的**主体。**

```
// Implementing the remote interface 
public class ImplExample implements Hello {  

   // Implementing the interface method 
   public void printMsg() {  
      System.out.println("This is an example RMI program");  
   }  
} 

```

## 开发服务器程序

RMI服务器程序应该实现远程接口或扩展实现类。在这里，我们应该创建一个远程对象并将其绑定到**RMIregistry**。

开发服务器程序 -

*   创建一个要从其中调用远程对象的客户端类。

*   **通过实例化实现类来创建远程对象**，如下所示。

*   使用属于包**java.rmi.server的****UnicastRemoteObject**类的方法**exportObject()**导出远程对象。

*****   使用属于**java.rmi.registry包的****LocateRegistry类的****getRegistry()**方法获取 RMI 注册表。

    *****   **使用名为Registry**的类的**bind()**方法将创建的远程对象绑定到注册表。向此方法传递一个表示绑定名称和导出的对象的字符串作为参数。******** 

 ******以下是 RMI 服务器程序的示例。

```
import java.rmi.registry.Registry; 
import java.rmi.registry.LocateRegistry; 
import java.rmi.RemoteException; 
import java.rmi.server.UnicastRemoteObject; 

public class Server extends ImplExample { 
   public Server() {} 
   public static void main(String args[]) { 
      try { 
         // Instantiating the implementation class 
         ImplExample obj = new ImplExample(); 

         // Exporting the object of implementation class  
         // (here we are exporting the remote object to the stub) 
         Hello stub = (Hello) UnicastRemoteObject.exportObject(obj, 0);  

         // Binding the remote object (stub) in the registry 
         Registry registry = LocateRegistry.getRegistry(); 

         registry.bind("Hello", stub);  
         System.err.println("Server ready"); 
      } catch (Exception e) { 
         System.err.println("Server exception: " + e.toString()); 
         e.printStackTrace(); 
      } 
   } 
} 

```

## 开发客户端程序

在其中编写客户端程序，获取远程对象并使用该对象调用所需的方法。

开发客户端程序 -

*   从您打算调用远程对象的位置创建一个客户端类。

*   使用属于**java.rmi.registry包的****LocateRegistry类的****getRegistry()**方法获取 RMI 注册表。

*****   使用属于包**java.rmi.registry的****Registry**类的方法**lookup()**从注册表中获取对象。

     ****对于此方法，您需要将表示绑定名称的字符串值作为参数传递。这将返回您远程对象。**** *****   Lookup() 返回一个 Remote 类型的对象，将其向下转换为 Hello 类型。

    *   最后使用获得的远程对象调用所需的方法。******** 

 ******以下是 RMI 客户端程序的示例。

```
import java.rmi.registry.LocateRegistry; 
import java.rmi.registry.Registry;  

public class Client {  
   private Client() {}  
   public static void main(String[] args) {  
      try {  
         // Getting the registry 
         Registry registry = LocateRegistry.getRegistry(null); 

         // Looking up the registry for the remote object 
         Hello stub = (Hello) registry.lookup("Hello"); 

         // Calling the remote method using the obtained object 
         stub.printMsg(); 

         // System.out.println("Remote method invoked"); 
      } catch (Exception e) {
         System.err.println("Client exception: " + e.toString()); 
         e.printStackTrace(); 
      } 
   } 
}

```

## 编译应用程序

编译应用程序 -

*   编译远程接口。
*   编译实现类。
*   编译服务器程序。
*   编译客户端程序。

或者，

打开存储所有程序的文件夹并编译所有 Java 文件，如下所示。

```
Javac *.java

```

![存储程序](img/0d476134bfb2dec48c71b80d46649e96.png)

## 执行应用程序

**步骤 1** -使用以下命令启动**rmi注册表。**

```
start rmiregistry

```

![开始执行](img/4c53a8c0f972b0a017e6639f541eb6ff.png)

这将在单独的窗口上启动**rmi**注册表，如下所示。

![独立窗口](img/517154b44c1e93e28fa66015796898da.png)

**步骤 2** - 运行服务器类文件，如下所示。

```
Java Server

```

![运行服务器](img/d1a3d9e454838da7e03fd7f2b3491b0f.png)

**步骤 3** - 运行客户端类文件，如下所示。

```
java Client 

```

![运行客户端](img/2b655b14e401502df799e38ea6686d69.png)

**验证**- 一旦启动客户端，您就会在服务器中看到以下输出。

![输出](img/a9e7b54758cf55a20bf508bf4384ae1a.png)

# Java RMI - GUI 应用程序

在上一章中，我们创建了一个示例 RMI 应用程序。在本章中，我们将解释如何创建 RMI 应用程序，其中客户端调用显示 GUI 窗口 (JavaFX) 的方法。

## 定义远程接口

在这里，我们定义了一个名为**Hello**的远程接口，其中包含一个名为**animation()**的方法。

```
import java.rmi.Remote; 
import java.rmi.RemoteException;  

// Creating Remote interface for our application 
public interface Hello extends Remote { 
   void animation() throws RemoteException; 
}

```

## 开发实现类

在此应用程序的实现类（远程对象）中，我们尝试使用 JavaFX 创建一个显示 GUI 内容的窗口。

```
import javafx.animation.RotateTransition;  
import javafx.application.Application;  
import javafx.event.EventHandler;   

import javafx.scene.Group;  
import javafx.scene.PerspectiveCamera;  
import javafx.scene.Scene;  
import javafx.scene.control.TextField;  
import javafx.scene.input.KeyEvent;  
import javafx.scene.paint.Color;  
import javafx.scene.paint.PhongMaterial; 

import javafx.scene.shape.Box;  
import javafx.scene.text.Font;  
import javafx.scene.text.FontWeight;
import javafx.scene.text.Text;   
import javafx.scene.transform.Rotate;  

import javafx.stage.Stage;  
import javafx.util.Duration;  

// Implementing the remote interface 
public class FxSample extends Application implements Hello {  
   @Override  
   public void start(Stage stage) { 
      // Drawing a Box  
      Box box = new Box();  

      // Setting the properties of the Box  
      box.setWidth(150.0);  
      box.setHeight(150.0);    
      box.setDepth(100.0);  

      // Setting the position of the box  
      box.setTranslateX(350);   
      box.setTranslateY(150);  
      box.setTranslateZ(50);  

      // Setting the text  
      Text text = new Text(
         "Type any letter to rotate the box, and click on the box to stop the rotation");

      // Setting the font of the text  
      text.setFont(Font.font(null, FontWeight.BOLD, 15));      

      // Setting the color of the text  
      text.setFill(Color.CRIMSON);  

      // Setting the position of the text  
      text.setX(20);  
      text.setY(50); 

      // Setting the material of the box  
      PhongMaterial material = new PhongMaterial();   
      material.setDiffuseColor(Color.DARKSLATEBLUE);   

      // Setting the diffuse color material to box  
      box.setMaterial(material);        

      // Setting the rotation animation to the box     
      RotateTransition rotateTransition = new RotateTransition();  

      // Setting the duration for the transition  
      rotateTransition.setDuration(Duration.millis(1000));  

      // Setting the node for the transition  
      rotateTransition.setNode(box);        

      // Setting the axis of the rotation  
      rotateTransition.setAxis(Rotate.Y_AXIS);  

      // Setting the angle of the rotation 
      rotateTransition.setByAngle(360);  

      // Setting the cycle count for the transition  
      rotateTransition.setCycleCount(50);  

      // Setting auto reverse value to false  
      rotateTransition.setAutoReverse(false);   

      // Creating a text filed  
      TextField textField = new TextField();    

      // Setting the position of the text field  
      textField.setLayoutX(50);  
      textField.setLayoutY(100);  

      // Handling the key typed event  
      EventHandler<KeyEvent> eventHandlerTextField = new EventHandler<KeyEvent>() {  
         @Override  
         public void handle(KeyEvent event) {  
            // Playing the animation  
            rotateTransition.play();  
         }            
      };               

      // Adding an event handler to the text feld  
      textField.addEventHandler(KeyEvent.KEY_TYPED, eventHandlerTextField);  

      // Handling the mouse clicked event(on box)  
      EventHandler<javafx.scene.input.MouseEvent> eventHandlerBox =  
         new EventHandler<javafx.scene.input.MouseEvent>() {  
         @Override  
         public void handle(javafx.scene.input.MouseEvent e) {  
            rotateTransition.stop();   
         }  
      };  

      // Adding the event handler to the box   
      box.addEventHandler(javafx.scene.input.MouseEvent.MOUSE_CLICKED, eventHandlerBox); 

      // Creating a Group object 
      Group root = new Group(box, textField, text);  

      // Creating a scene object  
      Scene scene = new Scene(root, 600, 300);       

      // Setting camera  
      PerspectiveCamera camera = new PerspectiveCamera(false);  
      camera.setTranslateX(0);  
      camera.setTranslateY(0);  
      camera.setTranslateZ(0);  
      scene.setCamera(camera);   

      // Setting title to the Stage
      stage.setTitle("Event Handlers Example");  

      // Adding scene to the stage  
      stage.setScene(scene);  

      // Displaying the contents of the stage  
      stage.show();  
   }  

   // Implementing the interface method 
   public void animation() {  
      launch();  
   }  
}

```

## 服务器程序

RMI服务器程序应该实现远程接口或扩展实现类。在这里，我们应该创建一个远程对象并将其绑定到**RMIregistry**。

以下是该应用程序的服务器程序。***在这里，我们将扩展上面创建的类，创建一个远程对象，并使用绑定名称hello***将其注册到 RMI 注册表。

```
import java.rmi.registry.Registry; 
import java.rmi.registry.LocateRegistry; 
import java.rmi.RemoteException; 
import java.rmi.server.UnicastRemoteObject; 

public class Server extends FxSample { 
   public Server() {} 
   public static void main(String args[]) { 
      try { 
         // Instantiating the implementation class 
         FxSample obj = new FxSample();

         // Exporting the object of implementation class  
         // (here we are exporting the remote object to the stub) 
         Hello stub = (Hello) UnicastRemoteObject.exportObject(obj, 0);  

         // Binding the remote object (stub) in the registry 
         Registry registry = LocateRegistry.getRegistry(); 

         registry.bind("Hello", stub);  
         System.err.println("Server ready"); 
      } catch (Exception e) { 
         System.err.println("Server exception: " + e.toString()); 
         e.printStackTrace(); 
      } 
   } 
}

```

## 客户程序

以下是该应用程序的客户端程序。在这里，我们获取远程对象并调用其名为**animation()**的方法。

```
import java.rmi.registry.LocateRegistry; 
import java.rmi.registry.Registry;  

public class Client { 
   private Client() {} 
   public static void main(String[] args) {  
      try { 
         // Getting the registry 
         Registry registry = LocateRegistry.getRegistry(null); 

         // Looking up the registry for the remote object 
         Hello stub = (Hello) registry.lookup("Hello"); 

         // Calling the remote method using the obtained object 
         stub.animation(); 

         System.out.println("Remote method invoked"); 
      } catch (Exception e) {
         System.err.println("Client exception: " + e.toString()); 
         e.printStackTrace(); 
      } 
   } 
}

```

## 运行示例的步骤

以下是运行 RMI 示例的步骤。

**步骤 1** - 打开存储所有程序的文件夹并编译所有 Java 文件，如下所示。

```
Javac *.java

```

![存储程序](img/0d476134bfb2dec48c71b80d46649e96.png)

**步骤 2** -使用以下命令启动**rmi注册表。**

```
start rmiregistry

```

![开始执行](img/4c53a8c0f972b0a017e6639f541eb6ff.png)

这将在单独的窗口上启动**rmi**注册表，如下所示。

![独立窗口](img/517154b44c1e93e28fa66015796898da.png)

**步骤 3** - 运行服务器类文件，如下所示。

```
Java Server

```

![运行服务器](img/d1a3d9e454838da7e03fd7f2b3491b0f.png)

**步骤 4** - 运行客户端类文件，如下所示。

```
java Client

```

![客户类别](img/c4784a9a43c459fc967167a0a3e207cd.png)

**验证**- 一旦启动客户端，您就会在服务器中看到以下输出。

![事件处理程序](img/2bde48e19800f0693d2ac3fd19830e18.png)

# Java RMI - 数据库应用程序

在上一章中，我们创建了一个示例 RMI 应用程序，其中客户端调用显示 GUI 窗口 (JavaFX) 的方法。

在本章中，我们将通过一个示例来了解客户端程序如何检索驻留在服务器上的 MySQL 数据库中的表记录。

假设我们的数据库**详细信息中有一个名为****student_data**的表，如下所示。

 **```
+----+--------+--------+------------+---------------------+ 
| ID | NAME   | BRANCH | PERCENTAGE | EMAIL               | 
+----+--------+--------+------------+---------------------+ 
|  1 | Ram    | IT     |         85 | ram123@gmail.com    | 
|  2 | Rahim  | EEE    |         95 | rahim123@gmail.com  | 
|  3 | Robert | ECE    |         90 | robert123@gmail.com | 
+----+--------+--------+------------+---------------------+ 

```

假设用户名为**myuser**，密码为**password**。

## 创建学生班级

**使用setter**和**getter**方法创建一个**Student**类，如下所示。

 ****```
public class Student implements java.io.Serializable {   
   private int id, percent;   
   private String name, branch, email;    

   public int getId() { 
      return id; 
   } 
   public String getName() { 
      return name; 
   } 
   public String getBranch() { 
      return branch; 
   } 
   public int getPercent() { 
      return percent; 
   } 
   public String getEmail() { 
      return email; 
   } 
   public void setID(int id) { 
      this.id = id; 
   } 
   public void setName(String name) { 
      this.name = name; 
   } 
   public void setBranch(String branch) { 
      this.branch = branch; 
   } 
   public void setPercent(int percent) { 
      this.percent = percent; 
   } 
   public void setEmail(String email) { 
      this.email = email; 
   } 
}

```

## 定义远程接口

定义远程接口。在这里，我们定义了一个名为**Hello**的远程接口，其中包含一个名为**getStudents ()**的方法。**此方法返回一个列表，其中包含Student**类的对象。

```
import java.rmi.Remote; 
import java.rmi.RemoteException; 
import java.util.*;

// Creating Remote interface for our application 
public interface Hello extends Remote {  
   public List<Student> getStudents() throws Exception;  
}

```

## 开发实现类

创建一个类并实现上面创建的**接口。**

这里我们正在实现**Remote 接口**的**getStudents()**方法。**当您调用此方法时，它会检索名为Student_data**的表的记录。使用其 setter 方法将这些值设置到 Student 类，将其添加到列表对象并返回该列表。

 ****```
import java.sql.*; 
import java.util.*;  

// Implementing the remote interface 
public class ImplExample implements Hello {  

   // Implementing the interface method 
   public List<Student> getStudents() throws Exception {  
      List<Student> list = new ArrayList<Student>();   

      // JDBC driver name and database URL 
      String JDBC_DRIVER = "com.mysql.jdbc.Driver";   
      String DB_URL = "jdbc:mysql://localhost:3306/details";  

      // Database credentials 
      String USER = "myuser"; 
      String PASS = "password";  

      Connection conn = null; 
      Statement stmt = null;  

      //Register JDBC driver 
      Class.forName("com.mysql.jdbc.Driver");   

      //Open a connection
      System.out.println("Connecting to a selected database..."); 
      conn = DriverManager.getConnection(DB_URL, USER, PASS); 
      System.out.println("Connected database successfully...");  

      //Execute a query 
      System.out.println("Creating statement..."); 

      stmt = conn.createStatement();  
      String sql = "SELECT * FROM student_data"; 
      ResultSet rs = stmt.executeQuery(sql);  

      //Extract data from result set 
      while(rs.next()) { 
         // Retrieve by column name 
         int id  = rs.getInt("id"); 

         String name = rs.getString("name"); 
         String branch = rs.getString("branch"); 

         int percent = rs.getInt("percentage"); 
         String email = rs.getString("email");  

         // Setting the values 
         Student student = new Student(); 
         student.setID(id); 
         student.setName(name); 
         student.setBranch(branch); 
         student.setPercent(percent); 
         student.setEmail(email); 
         list.add(student); 
      } 
      rs.close(); 
      return list;     
   }  
}

```

## 服务器程序

RMI服务器程序应该实现远程接口或扩展实现类。在这里，我们应该创建一个远程对象并将其绑定到**RMI 注册表**。

以下是该应用程序的服务器程序。***在这里，我们将扩展上面创建的类，创建一个远程对象并使用绑定名称hello***将其注册到 RMI 注册表。

```
import java.rmi.registry.Registry; 
import java.rmi.registry.LocateRegistry; 
import java.rmi.RemoteException; 
import java.rmi.server.UnicastRemoteObject; 

public class Server extends ImplExample { 
   public Server() {} 
   public static void main(String args[]) { 
      try { 
         // Instantiating the implementation class 
         ImplExample obj = new ImplExample(); 

         // Exporting the object of implementation class (
            here we are exporting the remote object to the stub) 
         Hello stub = (Hello) UnicastRemoteObject.exportObject(obj, 0);  

         // Binding the remote object (stub) in the registry 
         Registry registry = LocateRegistry.getRegistry(); 

         registry.bind("Hello", stub);  
         System.err.println("Server ready"); 
      } catch (Exception e) { 
         System.err.println("Server exception: " + e.toString()); 
         e.printStackTrace(); 
      } 
   } 
}

```

## 客户程序

以下是该应用程序的客户端程序。在这里，我们获取远程对象并调用名为**getStudents()**的方法。它从列表对象中检索表的记录并显示它们。

```
import java.rmi.registry.LocateRegistry; 
import java.rmi.registry.Registry; 
import java.util.*;  

public class Client {  
   private Client() {}  
   public static void main(String[] args)throws Exception {  
      try { 
         // Getting the registry 
         Registry registry = LocateRegistry.getRegistry(null); 

         // Looking up the registry for the remote object 
         Hello stub = (Hello) registry.lookup("Hello"); 

         // Calling the remote method using the obtained object 
         List<Student> list = (List)stub.getStudents(); 
         for (Student s:list)v { 

            // System.out.println("bc "+s.getBranch()); 
            System.out.println("ID: " + s.getId()); 
            System.out.println("name: " + s.getName()); 
            System.out.println("branch: " + s.getBranch()); 
            System.out.println("percent: " + s.getPercent()); 
            System.out.println("email: " + s.getEmail()); 
         }  
      // System.out.println(list); 
      } catch (Exception e) { 
         System.err.println("Client exception: " + e.toString()); 
         e.printStackTrace(); 
      } 
   } 
}

```

## 运行示例的步骤

以下是运行 RMI 示例的步骤。

**步骤 1** - 打开存储所有程序的文件夹并编译所有 Java 文件，如下所示。

```
Javac *.java   

```

![存储程序](img/0d476134bfb2dec48c71b80d46649e96.png)

**步骤 2** -使用以下命令启动**rmi注册表。**

```
start rmiregistry

```

![开始执行](img/4c53a8c0f972b0a017e6639f541eb6ff.png)

这将在单独的窗口上启动**rmi**注册表，如下所示。

![独立窗口](img/517154b44c1e93e28fa66015796898da.png)

**步骤 3** - 运行服务器类文件，如下所示。

```
Java Server

```

![运行服务器](img/d1a3d9e454838da7e03fd7f2b3491b0f.png)

**步骤 4** - 运行客户端类文件，如下所示。

```
java Client

```

![客户档案](img/dc90bfdbe499c9414b1f8c307950b50f.png)************************