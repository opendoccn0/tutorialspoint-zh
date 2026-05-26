# 实体框架 - 跟踪更改

实体框架提供了跟踪对实体及其关系所做的更改的能力，因此当调用上下文的 `SaveChanges` 方法时，会在数据库上进行正确的更新。这是实体框架的一个关键特性。

## 更改跟踪概述

*   更改跟踪在向实体集合添加新记录、修改或删除现有实体时跟踪更改。
*   然后所有更改都由 `DbContext` 级别保留。
*   如果在 `DbContext` 对象被销毁之前未保存这些跟踪更改，它们就会丢失。
*   `DbChangeTracker` 类为您提供有关上下文正在跟踪的当前实体的所有信息。
*   要通过上下文跟踪任何实体，它必须具有主键属性。

## 禁用更改跟踪

在实体框架中，默认情况下启用更改跟踪。您还可以通过将 `DbContext` 的 `AutoDetectChangesEnabled` 属性设置为 `false` 来禁用更改跟踪。如果此属性设置为 `true`，则实体框架将维护实体的状态。

```csharp
using (var context = new UniContextEntities()) {
   context.Configuration.AutoDetectChangesEnabled = true;
}
```

## 示例1：检索数据

让我们看一下以下示例，其中从数据库检索学生及其注册情况。

```csharp
class Program {
    static void Main(string[] args) {
        using (var context = new UniContextEntities()) {
            context.Configuration.AutoDetectChangesEnabled = true;
            Console.WriteLine("Retrieve Student");

            var student = (from s in context.Students where s.FirstMidName == 
                "Ali" select s).FirstOrDefault<Student>();

            string name = student.FirstMidName + " " + student.LastName;
            Console.WriteLine("ID: {0}, Name: {1}", student.ID, name);
            Console.WriteLine();
            Console.WriteLine("Retrieve all related enrollments");

            foreach (var enrollment in student.Enrollments) {
                Console.WriteLine("Enrollment ID: {0}, Course ID: {1}", 
                    enrollment.EnrollmentID, enrollment.CourseID);
            }

            Console.WriteLine();
            Console.WriteLine("Context tracking changes of {0} entity.", 
                context.ChangeTracker.Entries().Count());

            var entries = context.ChangeTracker.Entries();

            foreach (var entry in entries) {
                Console.WriteLine("Entity Name: {0}", entry.Entity.GetType().Name);
                Console.WriteLine("Status: {0}", entry.State);
            }

            Console.ReadKey();
        }
    }
}
```

编译并执行上述示例后，您将收到以下输出。

```
Retrieve Student 
ID: 1, Name: Ali Alexander
Retrieve all related enrollments
       Enrollment ID: 1, Course ID: 1050
       Enrollment ID: 2, Course ID: 4022
       Enrollment ID: 3, Course ID: 4041
Context tracking changes of 4 entity.
Entity Name: Student
Status: Unchanged
Entity Name: Enrollment
Status: Unchanged
Entity Name: Enrollment
Status: Unchanged
Entity Name: Enrollment
Status: Unchanged
```

您可以看到所有数据仅从数据库中检索，这就是所有实体的状态未更改的原因。

## 示例2：修改数据

现在让我们看一下另一个简单的示例，在该示例中，我们将再添加一个注册并从数据库中删除一个学生。以下是添加新注册并删除一名学生的代码。

```csharp
class Program {
    static void Main(string[] args) {
        using (var context = new UniContextEntities()) {
            context.Configuration.AutoDetectChangesEnabled = true;

            Enrollment enr = new Enrollment() { 
                StudentID = 1, CourseID = 3141 
            };

            Console.WriteLine("Adding New Enrollment");
            context.Enrollments.Add(enr);
            Console.WriteLine("Delete Student");

            var student = (from s in context.Students where s.ID == 
                23 select s).SingleOrDefault<Student>();

            context.Students.Remove(student);
            Console.WriteLine("");

            Console.WriteLine("Context tracking changes of {0} entity.", 
                context.ChangeTracker.Entries().Count());
            var entries = context.ChangeTracker.Entries();

            foreach (var entry in entries) {
                Console.WriteLine("Entity Name: {0}", entry.Entity.GetType().Name);
                Console.WriteLine("Status: {0}", entry.State);
            }

            Console.ReadKey();
        }
    }
}
```

当上面的示例被编译并执行时，您将收到以下输出。

```
Adding New Enrollment
Delete Student
Context tracking changes of 2 entity.
Entity Name: Enrollment
Status: Added
Entity Name: Student
Status: Deleted
```

您现在可以看到注册实体的状态设置为已添加，而学生实体的状态已删除，因为已添加新的注册并从数据库中删除了一名学生。

## 总结

我们建议您逐步执行上述示例，以便更好地理解。