# 实体框架 - 断开连接的实体

在本章中，让我们看看如何对上下文未跟踪的实体进行更改。没有被上下文跟踪的实体被称为“断开连接”的实体。

*   对于大多数单层应用程序（用户界面和数据库访问层在同一应用程序进程中运行），您可能只是对上下文跟踪的实体执行操作。
*   对断开连接的实体的操作在 N 层应用程序中更为常见。
*   N 层应用程序涉及在服务器上获取一些数据并通过网络将其返回到客户端计算机。
*   然后，客户端应用程序在将数据返回到服务器进行持久保存之前对其进行操作。

## 处理步骤

以下是需要对断开连接的实体图甚至单个断开连接的实体执行的两个步骤。

*   将实体附加到新的上下文实例，并使上下文了解这些实体。
*   手动为这些实体设置适当的 `EntityStates`。

![更改为实体](img/be38c4a4b2700ecbda2ebcbedb6d5ee6.png)

## 代码示例：添加实体

让我们看一下下面的代码，其中 `Student` 实体添加了两个 `Enrollment` 实体。

```csharp
class Program {
    static void Main(string[] args) {
        var student = new Student {
            ID = 1001,
            FirstMidName = "Wasim",
            LastName = "Akram",
            EnrollmentDate = DateTime.Parse("2015-10-10"), 
            Enrollments = new List<Enrollment> {
                new Enrollment{EnrollmentID = 2001,CourseID = 4022, StudentID = 1001 },
                new Enrollment{EnrollmentID = 2002,CourseID = 4025, StudentID = 1001 },
            }
        };

        using (var context = new UniContextEntities()) {
            context.Students.Add(student);
            Console.WriteLine("New Student ({0} {1}): {2}", 
                student.FirstMidName, student.LastName, context.Entry(student).State);

            foreach (var enrollment in student.Enrollments) {
                Console.WriteLine("Enrollment ID: {0} State: {1}", 
                    enrollment.EnrollmentID, context.Entry(enrollment).State);
            }

            Console.WriteLine("Press any key to exit...");
            Console.ReadKey();
        }
    } 
}
```

*   该代码构造一个新的 `Student` 实例，该实例还在其 `Enrollments` 属性中引用两个新的 `Enrollment` 实例。
*   然后使用 `Add` 方法将新的 `Student` 添加到上下文中。
*   添加学生后，代码将使用 `DbContext.Entry` 方法来访问实体框架拥有的有关新学生的更改跟踪信息。
*   根据此更改跟踪信息，`State` 属性用于写出实体的当前状态。
*   然后，对新学生引用的每个新创建的注册重复此过程。如果运行该应用程序，您将收到以下输出 -

```
New Student   (Wasim  Akram): Added
Enrollment ID: 2001 State: Added
Enrollment ID: 2002 State: Added
Press any key to exit...
```

## DbSet.Add 与 DbSet.Attach

`DbSet.Add` 用于告知实体框架有关新实体的信息，而 `DbSet.Attach` 用于告知实体框架有关现有实体的信息。`Attach` 方法将把实体标记为 `Unchanged` 状态。

让我们看一下以下 C# 代码，其中将断开连接的实体附加到 `DbContext`。

```csharp
class Program {
    static void Main(string[] args) {
        var student = new Student {
            ID = 1001,
            FirstMidName = "Wasim",
            LastName = "Akram",
            EnrollmentDate = DateTime.Parse("2015-10-10"),
            Enrollments = new List<Enrollment> {
                new Enrollment { EnrollmentID = 2001, CourseID = 4022, StudentID = 1001 },
                new Enrollment { EnrollmentID = 2002, CourseID = 4025, StudentID = 1001 },
            }
        };

        using (var context = new UniContextEntities()) {
            context.Students.Attach(student);
            Console.WriteLine("New Student ({0} {1}): {2}", 
                student.FirstMidName, student.LastName, context.Entry(student).State);

            foreach (var enrollment in student.Enrollments) {
                Console.WriteLine("Enrollment ID: {0} State: {1}", enrollment.EnrollmentID, 
                    context.Entry(enrollment).State);
            }

            Console.WriteLine("Press any key to exit...");
            Console.ReadKey();
        }
    }
}
```

当使用 `Attach()` 方法执行上述代码时，您将收到以下输出。

```
New Student   (Wasim  Akram): Unchanged
Enrollment ID: 2001 State: Unchanged
Enrollment ID: 2002 State: Unchanged
Press any key to exit...
```