# 实体框架 - 事务

* * *

在实体框架的所有版本中，每当您执行**SaveChanges()**来插入、更新或删除数据库时，框架都会将该操作包装在事务中。当您调用 SaveChanges 时，上下文会自动启动一个事务，并根据持久性是否成功来提交或回滚该事务。

*   这对您来说都是透明的，您永远不需要处理它。

*   此事务仅持续足够长的时间来执行操作，然后完成。

*   当您执行另一个此类操作时，就会开始一个新事务。

实体框架 6 提供以下内容 -

## 数据库.BeginTransaction()

*   它是现有 DbContext 中为用户启动和完成事务的一种简单且更容易的方法。

*   它允许在同一事务中组合多个操作，因此要么全部提交，要么全部回滚。

*   它还允许用户更轻松地指定事务的隔离级别。

## 数据库.UseTransaction()

*   它允许 DbContext 使用在实体框架外部启动的事务。

让我们看一下以下示例，其中在单个事务中执行多个操作。代码如下：

```
class Program {

   static void Main(string[] args) {

      using (var context = new UniContextEntities()) {

         using (var dbContextTransaction = context.Database.BeginTransaction()) {

            try {

               Student student = new Student() {
                  ID = 200, 
                  FirstMidName = "Ali", 
                  LastName = "Khan", 
                  EnrollmentDate = DateTime.Parse("2015-12-1")
               };

               context.Students.Add(student);

               context.Database.ExecuteSqlCommand(@"UPDATE Course SET Title = 
                  'Calculus'" + "WHERE CourseID = 1045");

               var query = context.Courses.Where(c ⇒ c.CourseID == 1045);

               foreach (var item in query) {
                  Console.WriteLine(item.CourseID.ToString()
                     + " " + item.Title + " " + item.Credits);
               }

               context.SaveChanges();
               var query1 = context.Students.Where(s ⇒ s.ID == 200);

               foreach (var item in query1) {
                  Console.WriteLine(item.ID.ToString() 
                     + " " + item.FirstMidName + " " + item.LastName);
               }

               dbContextTransaction.Commit();
            } catch (Exception) {
               dbContextTransaction.Rollback();
            }

         }
      }
   }
}

```

*   开始事务需要打开底层存储连接。

*   因此，调用 Database.BeginTransaction() 将打开连接（如果尚未打开）。

*   如果 DbContextTransaction 打开了连接，那么它会在调用 Dispose() 时关闭它。