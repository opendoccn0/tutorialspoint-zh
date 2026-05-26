# 实体框架-数据库操作

在前面的章节中，您学习了定义实体数据模型的三种不同方法。

*   其中两个，数据库优先和模型优先，依赖于实体框架设计器与代码生成的结合。
*   第三个，Code First，让您跳过视觉设计器，只编写自己的代码。
*   无论您选择哪条路径，您最终都会得到域类，并且一个或多个实体框架 `DbContext` 类允许您检索和保留与这些类相关的数据。

应用程序中的 `DbContext` API 用作类和数据库之间的桥梁。`DbContext` 是实体框架中最重要的类之一。

*   它能够表达和执行查询。
*   它从数据库中获取查询结果并将其转换为模型类的实例。
*   它可以跟踪实体的更改，包括添加和删除，然后触发创建插入、更新和删除语句，并按需发送到数据库。

以下是本章中我们将对其执行不同操作的域广告上下文类。这与我们在数据库优先方法一章中创建的示例相同。

## 上下文类实现

```csharp
using System;
using System.Data.Entity;
using System.Data.Entity.Infrastructure;
using System.Data.Entity.Core.Objects;
using System.Linq;

namespace DatabaseFirstDemo {

   public partial class UniContextEntities : DbContext {

      public UniContextEntities(): base("name = UniContextEntities") {}

      protected override void OnModelCreating(DbModelBuilder modelBuilder) {
         throw new UnintentionalCodeFirstException();
      }

      public virtual DbSet<Course> Courses { get; set; }
      public virtual DbSet<Enrollment> Enrollments { get; set; }
      public virtual DbSet<Student> Students { get; set; }
   }
}
```

## 域类实现

### 课程班级

```csharp
namespace DatabaseFirstDemo {

   using System;
   using System.Collections.Generic;

   public partial class Course {

      [System.Diagnostics.CodeAnalysis.SuppressMessage("Microsoft.Usage", 
         "CA2214:DoNotCallOverridableMethodsInConstructors")]

      public Course() {
         this.Enrollments = new HashSet<Enrollment>();
      }

      public int CourseID { get; set; }
      public string Title { get; set; }
      public int Credits { get; set; }

      [System.Diagnostics.CodeAnalysis.SuppressMessage("Microsoft.Usage", 
         "CA2227:CollectionPropertiesShouldBeReadOnly")]

      public virtual ICollection<Enrollment> Enrollments { get; set; }
   }
}
```

### 学生班

```csharp
namespace DatabaseFirstDemo {

   using System;
   using System.Collections.Generic; 

   public partial class Student {

      [System.Diagnostics.CodeAnalysis.SuppressMessage("Microsoft.Usage", 
         "CA2214:DoNotCallOverridableMethodsInConstructors")]

      public Student() {
         this.Enrollments = new HashSet<Enrollment>();
      }

      public int ID { get; set; }
      public string LastName { get; set; }
      public string FirstMidName { get; set; }
      public System.DateTime EnrollmentDate { get; set; }

      [System.Diagnostics.CodeAnalysis.SuppressMessage("Microsoft.Usage", 
         "CA2227:CollectionPropertiesShouldBeReadOnly")]

      public virtual ICollection<Enrollment> Enrollments { get; set; }
   }
}
```

### 招生班级

```csharp
namespace DatabaseFirstDemo {

   using System;
   using System.Collections.Generic; 

   public partial class Enrollment {

      public int EnrollmentID { get; set; }
      public int CourseID { get; set; }
      public int StudentID { get; set; }
      public Nullable<int> Grade { get; set; }

      public virtual Course Course { get; set; }
      public virtual Student Student { get; set; }
   }
}
```

## 创建操作

使用实体框架添加新对象就像构造对象的新实例并使用 `DbSet` 上的 `Add` 方法注册它一样简单。以下代码可让您将新学生添加到数据库中。

```csharp
class Program {

   static void Main(string[] args) {

      var newStudent = new Student();

      //set student name

      newStudent.FirstMidName = "Bill";
      newStudent.LastName = "Gates";
      newStudent.EnrollmentDate = DateTime.Parse("2015-10-21");
      newStudent.ID = 100;

      //create DBContext object

      using (var dbCtx = new UniContextEntities()) {

         //Add Student object into Students DBset
         dbCtx.Students.Add(newStudent);

         // call SaveChanges method to save student into database
         dbCtx.SaveChanges();
      }
   }
}
```

## 更新操作

更改现有对象就像更新分配给要更改的属性的值并调用 `SaveChanges` 一样简单。例如，以下代码用于将 Ali 的姓氏从 Khan 更改为 Aslam。

```csharp
using (var context = new UniContextEntities()) {

   var student = (from d in context.Students where d.FirstMidName == "Ali" select d).Single();
   student.LastName = "Aslam";
   context.SaveChanges();
}
```

## 删除操作

要使用实体框架删除实体，请使用 `DbSet` 上的 `Remove` 方法。删除现有和新添加实体的工程。对已添加但尚未保存到数据库的实体调用`Remove`将取消该实体的添加。该实体将从更改跟踪器中删除，并且 `DbContext` 不再跟踪该实体。对正在更改跟踪的现有实体调用删除将在下次调用 `SaveChanges` 时注册该实体以进行删除。以下示例是从数据库中删除名字为 Ali 的学生的代码。

```csharp
using (var context = new UniContextEntities()) {
   var bay = (from d in context.Students where d.FirstMidName == "Ali" select d).Single();
   context.Students.Remove(bay);
   context.SaveChanges();
}
```

## 读操作

从数据库中读取现有数据非常简单。以下是检索学生表中所有数据的代码，然后将显示一个程序，其中按字母顺序显示学生的名字和姓氏。

```csharp
using (var db = new UniContextEntities()) {

   var query = from b in db.Students orderby b.FirstMidName select b;
   Console.WriteLine("All All student in the database:");

   foreach (var item in query) {
      Console.WriteLine(item.FirstMidName +" "+ item.LastName);
   }

   Console.WriteLine("Press any key to exit...");
   Console.ReadKey();
}
```