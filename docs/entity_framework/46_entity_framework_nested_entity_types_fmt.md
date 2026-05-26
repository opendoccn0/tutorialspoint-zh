# 实体框架 - 嵌套实体类型

在实体框架 6 之前，实体框架无法识别嵌套在其他实体或复杂类型中的实体或复杂类型。当实体框架生成模型时，嵌套类型就消失了。

让我们看一个简单的示例，其中我们的基本模型包含三个实体：学生、课程和注册。

*   让我们添加一个属性 `Identity`，它是一个 `Person` 类型。`Person` 是另一个实体，包含 `BirthDate` 和 `FatherName` 属性。
*   在实体框架术语中，因为它没有标识并且是实体的一部分，所以它是实体框架复杂类型，并且自实体框架的第一个版本以来我们实际上已经支持复杂类型。
*   `Person` 类型没有嵌套，如以下代码所示。

```csharp
public class Student {
   public int ID { get; set; }
   public string LastName { get; set; }
   public string FirstMidName { get; set; }
   public DateTime EnrollmentDate { get; set; }
   public Person Identity { get; set; }

   public virtual ICollection<Enrollment> Enrollments { get; set; }
}

public class Person {
   public Person(string fatherName, DateTime birthDate) {
      FatherName = fatherName;
      BirthDate = birthDate;
   }

   public string FatherName { get; set; }
   public DateTime BirthDate { get; set; }
}
```

实体框架在以前的版本中使用时也知道如何保留 `Person` 类型。

通过使用 `Entity Framework Power Tool`，我们将了解实体框架如何解释模型。右键单击 `Program.cs` 文件并选择 `Entity Framework` → `查看实体数据模型（只读）`

![框架电动工具](img/61687194e27504222ace8da399846279.png)

现在您将看到 `Identity` 属性是在 `Student` 类中定义的。

![身份属性](img/b2ba64645ba496805ee5240941caba67.png)

如果此 `Person` 类不会被任何其他实体使用，那么我们可以将其嵌套在 `Student` 类中，但这个早期版本的实体框架不承认嵌套类型。

在旧版本中，您再次生成模型，不仅无法识别该类型，而且因为它不存在，该属性也不存在，因此实体框架根本不会保留 `Person` 类型。

```csharp
public class Student {
   public int ID { get; set; }
   public string LastName { get; set; }
   public string FirstMidName { get; set; }
   public DateTime EnrollmentDate { get; set; }
   public Person Identity { get; set; }

   public virtual ICollection<Enrollment> Enrollments { get; set; }

   public class Person {
      public Person(string fatherName, DateTime birthDate) {
         FatherName = fatherName;
         BirthDate = birthDate;
      }

      public string FatherName { get; set; }
      public DateTime BirthDate { get; set; }
   }
}
```

使用实体框架 6，可以识别嵌套实体和复杂类型。在上面的代码中，您可以看到 `Person` 嵌套在 `Student` 类中。

当您使用 `Entity Framework Power Tool` 来显示 `Entity Framework` 这次如何解释模型时，会出现 true `Identity` 属性和 `Person` 复杂类型。因此实体框架将保留该数据。

![嵌套实体类型](img/28fe196da7043ecbcb8306c58dd996e7.png)

现在您可以看到 `Identity` 是一种嵌套实体类型，在 `Entity Framework 6` 之前不支持这种类型。

我们建议您逐步执行上述示例，以便更好地理解。