# 设计模式-MVC模式

* * *

MVC 模式代表模型-视图-控制器模式。该模式用于分离应用程序的关注点。

*   **模型**- 模型表示携带数据的对象或 JAVA POJO。如果数据发生变化，它还可以具有更新控制器的逻辑。

*   **视图**- 视图表示模型包含的数据的可视化。

*   **控制器**- 控制器作用于模型和视图。它控制进入模型对象的数据流，并在数据发生变化时更新视图。它将视图和模型分开。

## 执行

我们将创建一个*Student*对象作为模型。*StudentView*将是一个视图类，可以在控制台上打印学生详细信息，*StudentController*是控制器类，负责将数据存储在*Student*对象中并相应地更新视图*StudentView*。

*MVCPatternDemo*，我们的演示类，将使用*StudentController*来演示 MVC 模式的使用。

![MVC 模式 UML 图](img/28a453932c0f0a937f8db067c440db8d.png)

## 步骤1

创建模型。

*学生.java*

```
public class Student {
   private String rollNo;
   private String name;

   public String getRollNo() {
      return rollNo;
   }

   public void setRollNo(String rollNo) {
      this.rollNo = rollNo;
   }

   public String getName() {
      return name;
   }

   public void setName(String name) {
      this.name = name;
   }
}

```

## 第2步

创建视图。

*学生视图.java*

```
public class StudentView {
   public void printStudentDetails(String studentName, String studentRollNo){
      System.out.println("Student: ");
      System.out.println("Name: " + studentName);
      System.out.println("Roll No: " + studentRollNo);
   }
}

```

## 步骤3

创建控制器。

*StudentController.java*

```
public class StudentController {
   private Student model;
   private StudentView view;

   public StudentController(Student model, StudentView view){
      this.model = model;
      this.view = view;
   }

   public void setStudentName(String name){
      model.setName(name);		
   }

   public String getStudentName(){
      return model.getName();		
   }

   public void setStudentRollNo(String rollNo){
      model.setRollNo(rollNo);		
   }

   public String getStudentRollNo(){
      return model.getRollNo();		
   }

   public void updateView(){				
      view.printStudentDetails(model.getName(), model.getRollNo());
   }	
}

```

## 步骤4

使用*StudentController*方法演示 MVC 设计模式的用法。

*MVCPatternDemo.java*

```
public class MVCPatternDemo {
   public static void main(String[] args) {

      //fetch student record based on his roll no from the database
      Student model  = retriveStudentFromDatabase();

      //Create a view : to write student details on console
      StudentView view = new StudentView();

      StudentController controller = new StudentController(model, view);

      controller.updateView();

      //update model data
      controller.setStudentName("John");

      controller.updateView();
   }

   private static Student retriveStudentFromDatabase(){
      Student student = new Student();
      student.setName("Robert");
      student.setRollNo("10");
      return student;
   }
}

```

## 步骤5

验证输出。

```
Student: 
Name: Robert
Roll No: 10
Student: 
Name: John
Roll No: 10

```