# 实体框架-种子数据库

## Seed方法概述

在实体框架中，`Seed` 是在 EF 4.1 中引入的，可与数据库初始值设定项配合使用。`Seed`方法的总体思想是将数据初始化到由 Code First 创建或由迁移演变的数据库中。这些数据通常是测试数据，但也可能是参考数据，例如已知学生、课程等的列表。

## Seed方法执行流程

当数据初始化时，它会执行以下操作：

*   检查目标数据库是否已存在。
*   如果是，则将当前的 Code First 模型与数据库中元数据中存储的模型进行比较。
*   如果当前模型与数据库中的模型不匹配，则数据库将被删除。
*   如果数据库被删除或最初不存在，则会创建该数据库。
*   如果数据库已创建，则调用初始化器 `Seed` 方法。

`Seed` 方法将数据库上下文对象作为输入参数，方法中的代码使用该对象向数据库添加新实体。要将数据播种到数据库中，您需要重写 `Seed` 方法。

## 示例代码

我们来看下面的例子，其中一些默认数据是在内部类中初始化到数据库中的。

```csharp
private class UniDBInitializer<T> : DropCreateDatabaseAlways<MyContext> {

    protected override void Seed(MyContext context) {

        IList<Student> students = new List<Student>();

        students.Add(new Student() {
            FirstMidName = "Andrew", 
            LastName = "Peters", 
            EnrollmentDate = DateTime.Parse(DateTime.Today.ToString())
        });

        students.Add(new Student() {
            FirstMidName = "Brice", 
            LastName = "Lambson", 
            EnrollmentDate = DateTime.Parse(DateTime.Today.ToString())
        });

        students.Add(new Student() {
            FirstMidName = "Rowan", 
            LastName = "Miller", 
            EnrollmentDate = DateTime.Parse(DateTime.Today.ToString())
        });

        foreach (Student student in students)
            context.Students.Add(student);
        base.Seed(context);
    }
}
```

在上面的代码中，`student`表被初始化。您需要在上下文类中设置此数据库初始值设定项类，如以下代码所示。

```csharp
public MyContext() : base("name=MyContextDB") {
    Database.SetInitializer<MyContext>(new UniDBInitializer<MyContext>());
}
```

## 完整实现

以下是 `MyContext` 类的完整类实现，其中还包含 `DB` 初始值设定项类。

```csharp
public class MyContext : DbContext {

    public MyContext() : base("name=MyContextDB") {
        Database.SetInitializer<MyContext>(new UniDBInitializer<MyContext>());
    }

    public virtual DbSet<Course> Courses { get; set; }
    public virtual DbSet<Enrollment> Enrollments { get; set; }
    public virtual DbSet<Student> Students { get; set; }

    private class UniDBInitializer<T> : DropCreateDatabaseAlways<MyContext> {

        protected override void Seed(MyContext context) {

            IList<Student> students = new List<Student>();

            students.Add(new Student() {
                FirstMidName = "Andrew", 
                LastName = "Peters", 
                EnrollmentDate = DateTime.Parse(DateTime.Today.ToString()) 
            });

            students.Add(new Student() {
                FirstMidName = "Brice", 
                LastName = "Lambson", 
                EnrollmentDate = DateTime.Parse(DateTime.Today.ToString())
            });

            students.Add(new Student() {
                FirstMidName = "Rowan", 
                LastName = "Miller", 
                EnrollmentDate = DateTime.Parse(DateTime.Today.ToString())
            });

            foreach (Student student in students)
                context.Students.Add(student);
            base.Seed(context);
        }
    } 
}
```

## 执行结果

当上面的例子编译并执行后，您可以看到数据库中的数据，如下图所示。

![数据库中的数据](img/99b73ae3b9d24822b6dcbda0051089e7.png)

我们建议您逐步执行上述示例，以便更好地理解。