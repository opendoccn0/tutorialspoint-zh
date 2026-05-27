# TurboGears – 数据网格

ToscaWidgets 包含一个 DataGrid 控件，它提供了一种以表格形式显示数据的快速方法。DataGrid 对象声明如下 -

```
from tw2.forms import DataGrid
student_grid = DataGrid(fields = [('Name', 'name'),('City', 'city'),
   ('Address','address'), ('PINCODE', 'pincode')])
```

现在，`showgrid()` 函数检索 `student` 表中的所有记录并将数据公开到 `grid.html` 模板。首先是 `showgrid()` 函数的代码，然后是 `grid.html` 代码如下 -

## 显示网格（）

```
@expose('hello.templates.grid')
def showgrid(self):
   data = DBSession.query(student).all()
   return dict(page = 'grid', grid = student_grid, data = data)
```

## 网格.html

```
<!DOCTYPE html>
<html xmlns = "http://www.w3.org/1999/xhtml"
   xmlns:py = "http://genshi.edgewall.org/"
   lang = "en">

<head>
      <title>Student Registration Form</title>
   </head>

<body>
      <div id = "getting_started">
         <div>${grid.display(value = data)}</div>
      </div>
   </body>

</html>
```

在浏览器中输入 `http://localhost:8080/showlist` URL 时，将显示以下表格数据-

![形式](img/5ffdb869a62f783faed2c0ce851a5b51.png)