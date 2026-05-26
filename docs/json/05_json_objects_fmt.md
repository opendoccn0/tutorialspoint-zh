# JSON-对象

## 创建简单对象

JSON 对象可以使用 JavaScript 创建。让我们看看使用 JavaScript 创建 JSON 对象的各种方法 -

*   创建一个空对象 -
    ```
    var JSONObj = {};
    ```

*   创建一个新对象 -
    ```
    var JSONObj = new Object();
    ```

*   创建一个对象，其属性为`书名`，值为字符串，属性`价格`为数值。通过使用“.”运算符来访问属性 -
    ```
    var JSONObj = { "bookname ":"VB BLACK BOOK", "price":500 };
    ```

这是一个示例，显示使用 JSON 在 javascript 中创建对象，将以下代码保存为`json_object.htm` -

[*现场演示*](http://tpcg.io/FLjWLY)
```
<html>
   <head>
      <title>Creating Object JSON with JavaScript</title>
      <script language = "javascript" >
         var JSONObj = { "name" : "tutorialspoint.com", "year"  : 2005 };

         document.write("<h1>JSON with JavaScript example</h1>");
         document.write("<br>");
         document.write("<h3>Website Name = "+JSONObj.name+"</h3>");  
         document.write("<h3>Year = "+JSONObj.year+"</h3>");  
      </script>
   </head>

   <body>
   </body>	
</html>
```

现在让我们尝试使用 IE 或任何其他支持 javaScript 的浏览器打开[Json 对象。](/json/json_object.htm)它产生以下结果 -

![Json 对象](img/98086ecbc6e3e7ead383fee89b4d311c.png)

## 创建数组对象

以下示例显示使用 JSON 在 javascript 中创建数组对象，将以下代码保存为`json_array_object.htm` -

[*现场演示*](http://tpcg.io/NejcUu)
```
<html>
   <head>
      <title>Creation of array object in javascript using JSON</title>
      <script language = "javascript" >
         document.writeln("<h2>JSON array object</h2>");
         var books = { "Pascal" : [ 
            { "Name"  : "Pascal Made Simple", "price" : 700 },
            { "Name"  : "Guide to Pascal", "price" : 400 }],
            "Scala"  : [
               { "Name"  : "Scala for the Impatient", "price" : 1000 }, 
               { "Name"  : "Scala in Depth", "price" : 1300 }]    
         }    
         var i = 0
         document.writeln("<table border = '2'><tr>");

         for(i = 0;i<books.Pascal.length;i++) {	
            document.writeln("<td>");
            document.writeln("<table border = '1' width = 100 >");
            document.writeln("<tr><td><b>Name</b></td><td width = 50>" + books.Pascal[i].Name+"</td></tr>");
            document.writeln("<tr><td><b>Price</b></td><td width = 50>" + books.Pascal[i].price +"</td></tr>");
            document.writeln("</table>");
            document.writeln("</td>");
         }

         for(i = 0;i<books.Scala.length;i++) {
            document.writeln("<td>");
            document.writeln("<table border = '1' width = 100 >");
            document.writeln("<tr><td><b>Name</b></td><td width = 50>" + books.Scala[i].Name+"</td></tr>");
            document.writeln("<tr><td><b>Price</b></td><td width = 50>" + books.Scala[i].price+"</td></tr>");
            document.writeln("</table>");
            document.writeln("</td>");
         }

         document.writeln("</tr></table>");
      </script>
   </head>

   <body>
   </body>
</html>
```

现在让我们尝试使用 IE 或任何其他支持 javaScript 的浏览器打开[Json 数组对象。](/json/json_array_object.htm)它产生以下结果 -

![json 数组对象](img/f85626763bde8ad84887e054ee9a18e2.png)