# TurboGears – 分页

* * *

TurboGears 提供了一个名为 paginate() 的便捷装饰器来划分页面中的输出。该装饰器与 Exposure() 装饰器结合使用。@Paginate() 装饰器将查询结果的字典对象作为参数。另外，每页的记录数由 items_per_page 属性的值决定。确保将分页函数从 tg.decorators 导入到代码中。

在 root.py 中重写 listrec() 函数如下 -

```
from tg.decorators import paginate
class RootController(BaseController):
   @expose ("hello.templates.studentlist")
   @paginate("entries", items_per_page = 3)

   def listrec(self):
      entries = DBSession.query(student).all()
      return dict(entries = entries)

```

每页的项目设置为三个。

在studentlist.html模板中，通过在py:for指令下方添加tmpl_context.paginators.entries.pager()来启用页面导航。该模板的代码应如下所示 -

```
<html xmlns = "http://www.w3.org/1999/xhtml"
   xmlns:py = "http://genshi.edgewall.org/">

   <head>
      <link rel = "stylesheet" type = "text/css" media = "screen" 
         href = "${tg.url('/css/style.css')}" />
      <title>Welcome to TurboGears</title>
   </head>

   <body>

      <h1>Welcome to TurboGears</h1>

      <py:with vars = "flash = tg.flash_obj.render('flash', use_js = False)">
         <div py:if = "flash" py:replace = "Markup(flash)" />
      </py:with>

      <h2>Current Entries</h2>

      <table border = '1'>
         <thead>
            <tr>
               <th>Name</th>
               <th>City</th>
               <th>Address</th>
               <th>Pincode</th>
            </tr>
         </thead>

         <tbody>
            <py:for each = "entry in entries">
               <tr>
                  <td>${entry.name}</td>
                  <td>${entry.city}</td>
                  <td>${entry.address}</td>
                  <td>${entry.pincode}</td>
               </tr>
            </py:for>

            <div>${tmpl_context.paginators.entries.pager()}</div>
         </tbody>

      </table>

   </body>

</html>

```

在浏览器中输入**http://localhost:8080/listrec 。**显示表中的第一页记录。在此表的顶部，还可以看到页码的链接。

![记录](img/e7e92f402cab9476033eaa06011ac27c.png)

## 如何向 Datagrid 添加分页支持

还可以向数据网格添加分页支持。在以下示例中，分页数据网格设计用于显示操作按钮。为了激活操作按钮，数据网格对象是用以下代码构造的 -

```
student_grid = DataGrid(fields = [('Name', 'name'),('City', 'city'),
   ('Address','address'), ('PINCODE', 'pincode'),
   ('Action', lambda obj:genshi.Markup('<a
      href = "%s">Edit</a>' % url('/edit',
      params = dict(name = obj.name)))) ])

```

这里的操作按钮链接到数据网格中每行的名称参数。

重写**showgrid()**函数如下 -

```
@expose('hello.templates.grid')
@paginate("data", items_per_page = 3)

def showgrid(self):
   data = DBSession.query(student).all()
   return dict(page = 'grid', grid = student_grid, data = data)

```

浏览器显示分页数据网格如下 -

![报名表格](img/dfb1a6c4bbbecbd9f52b4fb30b6a750c.png)

通过单击第三行的“编辑”按钮，它将重定向到以下 URL **http://localhost:8080/edit?name=Rajesh+Patil**