# 实体框架 - 显式加载

当您禁用延迟加载时，仍然可以延迟加载相关实体，但必须通过显式调用来完成。

- 与延迟加载不同，查询运行时不会出现歧义或混淆的可能性。
- 为此，您可以在相关实体的条目上使用 `Load` 方法。
- 对于一对多关系，请调用 `Collection` 上的 `Load` 方法。
- 对于一对一关系，请调用 `Reference` 上的 `Load` 方法。

我们看下面的例子，禁用延迟加载，然后检索名字为 Ali 的学生。然后将学生信息写入控制台。如果您查看代码，也会写入注册信息，但尚未加载注册实体，因此不会执行 `foreach` 循环。

在显式加载 `Enrollments` 实体之后，现在学生信息和注册信息将写入控制台窗口。

```csharp
class Program {
    static void Main(string[] args) {
        using (var context = new UniContextEntities()) {
            context.Configuration.LazyLoadingEnabled = false;

            var student = (from s in context.Students where s.FirstMidName == 
                        "Ali" select s).FirstOrDefault<Student>();

            string name = student.FirstMidName + " " + student.LastName;
            Console.WriteLine("ID: {0}, Name: {1}", student.ID, name);

            foreach (var enrollment in student.Enrollments) {
                Console.WriteLine("Enrollment ID: {0}, Course ID: {1}", 
                    enrollment.EnrollmentID, enrollment.CourseID);
            }

            Console.WriteLine();
            Console.WriteLine("Explicitly loaded Enrollments");
            Console.WriteLine();

            context.Entry(student).Collection(s ⇒ s.Enrollments).Load();
            Console.WriteLine("ID: {0}, Name: {1}", student.ID, name);

            foreach (var enrollment in student.Enrollments) {
                Console.WriteLine("Enrollment ID: {0}, Course ID: {1}", 
                    enrollment.EnrollmentID, enrollment.CourseID);
            }

            Console.ReadKey();
        }
    }
}
```

执行上面的示例时，您将收到以下输出。首先仅显示学生信息，显式加载注册实体后，将显示学生及其相关注册信息。

```
ID: 1, Name: Ali Alexander
Explicitly loaded Enrollments
ID: 1, Name: Ali Alexander
       Enrollment ID: 1, Course ID: 1050
       Enrollment ID: 2, Course ID: 4022
       Enrollment ID: 3, Course ID: 4041
```

我们建议您逐步执行上述示例，以便更好地理解。