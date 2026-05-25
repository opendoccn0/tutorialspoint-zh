# 实体框架 - 存储过程

* * *

实体框架允许您使用实体数据模型中的存储过程来代替或结合其自动命令生成。

*   您可以使用存储过程对数据库表执行预定义的逻辑，并且许多组织都有要求使用这些存储过程的策略。

*   它还可以指定 EF 应使用存储过程来插入、更新或删除实体。

*   尽管动态构建的命令是安全、高效的，并且通常与您自己编写的命令一样好或更好，但在许多情况下，存储过程已经存在，并且您的公司实践可能会限制直接使用表。

*   或者，您可能只想显式控制存储中执行的内容，并且更喜欢创建存储过程。

以下示例从文件 → 新建 → 项目创建一个新项目。

![程序 新项目](img/d658c1ff72d76b50a9747254bfb32477.png)

**步骤 1** - 从中​​间窗格中选择控制台应用程序，然后在名称字段中输入 StoredProceduresDemo。

**步骤 2** - 在服务器资源管理器中右键单击您的数据库。

**步骤 3** - 选择“新建查询”并在 T-SQL 编辑器中输入以下代码以在数据库中添加新表。

```
IF NOT EXISTS (SELECT * FROM sys.objects WHERE object_id = 
   OBJECT_ID(N'[dbo].[StudentGrade]') AND type in (N'U'))

BEGIN

   CREATE TABLE [dbo].[StudentGrade](

      [EnrollmentID] [int] IDENTITY(1,1) NOT NULL,
      [CourseID] [int] NOT NULL,
      [StudentID] [int] NOT NULL,
      [Grade] [decimal](3, 2) NULL,

      CONSTRAINT [PK_StudentGrade] PRIMARY KEY CLUSTERED (
         [EnrollmentID] ASC
      )

      WITH (IGNORE_DUP_KEY = OFF) ON [PRIMARY]

   ) ON [PRIMARY]

END
GO

```

**步骤 4** - 右键单击​​编辑器并选择执行。

![编辑](img/b8628cad095b2e78ee77c02a5cbffd77.png)

**步骤 5** - 右键单击​​您的数据库，然后单击刷新。您将在数据库中看到新添加的表。

**步骤 6** - 在服务器资源管理器中，再次右键单击您的数据库。

![服务器数据库](img/58586283d93a99c1c25f2701695e1712.png)

**步骤 7** - 选择“新建查询”并在 T-SQL 编辑器中输入以下代码以在数据库中添加存储过程，这将返回学生成绩。

```
IF NOT EXISTS (SELECT * FROM sys.objects WHERE object_id = 
   OBJECT_ID(N'[dbo].[GetStudentGrades]') AND type in (N'P', N'PC'))

BEGIN

   EXEC dbo.sp_executesql @statement = N'
   CREATE PROCEDURE [dbo].[GetStudentGrades]
   @StudentID int
   AS
   SELECT EnrollmentID, Grade, CourseID, StudentID FROM dbo.StudentGrade 
   WHERE StudentID = @StudentID
   '
END
GO

```

**步骤 8** - 右键单击​​编辑器并选择执行。

![执行](img/579fcb76cdcac8444bc26283d13de044.png)

**步骤 9** - 右键单击​​您的数据库，然后单击刷新。您将看到数据库中创建了一个存储过程。

![存储过程已创建](img/0b40cccfd0d0348f1fae3503e4d671ba.png)

**步骤 10** - 右键单击​​“解决方案资源管理器”中的项目名称，然后选择“添加”→“新项目”。

**步骤 11** - 然后在模板窗格中选择 ADO.NET 实体数据模型。

![模板面板](img/2356086de687002016235954680c7182.png)

**步骤 12** - 输入 SPModel 作为名称，然后单击添加。

**步骤 13** - 在“选择模型内容”对话框中，从数据库中选择 EF 设计器，然后单击“下一步”。

![型号内容](img/efc0a1603d67837b57dad2882621a991.png)

**步骤 14** - 选择您的数据库并单击下一步。

![数据库1](img/f5f9e643857f72dcb7bd6a414149979d.png)

**步骤 15** - 在“选择数据库对象”对话框中单击表、视图。

![数据库对象](img/16dd96cc0a9c887c9d7e842aa22cbd36.png)

**步骤 16** - 选择位于“存储过程和函数”节点下的 GetStudentGradesForCourse 函数，然后单击“完成”。

**步骤 17** - 选择“视图”→“其他窗口”→“实体数据模型浏览器”，然后右键单击“函数导入”下的“GetStudentGrades”，然后选择“编辑”。

![实体浏览器](img/6becffa2c6818eebb064920353e6c29c.png)

它将产生以下对话框。

![实体浏览器对话框](img/c024e713ef97ce1b53847588ac81154f.png)

**步骤 18** - 单击“实体”单选按钮，然后从组合框中选择 StudentGrade 作为此存储过程的返回类型，然后单击“确定”。

让我们看一下下面的 C# 代码，其中通过将学生 ID 作为参数传递到 GetStudentGrades 存储过程来检索所有成绩。

```
class Program {

   static void Main(string[] args) {

      using (var context = new UniContextEntities()) {

         int studentID = 22;
         var studentGrades = context.GetStudentGrades(studentID);

         foreach (var student in studentGrades) {
            Console.WriteLine("Course ID: {0}, Title: {1}, Grade: {2} ", 
               student.CourseID, student.Course.Title, student.Grade);
         }

         Console.ReadKey();

      }
   }
}

```

当上面的代码被编译并执行时，您将收到以下输出 -

```
Course ID: 4022, Title: Microeconomics, Grade: 3.00
Course ID: 4041, Title: Macroeconomics, Grade: 3.50

```

我们建议您逐步执行上述示例，以便更好地理解。