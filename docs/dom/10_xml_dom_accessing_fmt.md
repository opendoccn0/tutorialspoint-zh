# XML DOM - 访问

在本章中，我们将研究如何访问被视为 XML 文档信息单元的 XML DOM 节点。XML DOM 的节点结构允许开发人员在树中导航以查找特定信息并同时访问该信息。

## 访问节点

以下是访问节点的三种方式 -

*   通过使用`getElementsByTagName()`方法
*   通过循环或遍历节点树
*   通过导航节点树，使用节点关系

## 通过标签名称获取元素()

该方法允许通过指定节点名称来访问节点的信息。它还允许访问节点列表和节点列表长度的信息。

### 句法

`getElementsByTagName()` 方法具有以下语法 -

```
node.getElementsByTagName("tagname");
```

其中，

*   `node` - 是文档节点。
*   `tagname` - 保存您想要获取其值的节点的名称。

### 例子

以下是一个简单的程序，说明了 `getElementsByTagName` 方法的用法。

```
<!DOCTYPE html>
<html>
   <body>
      <div>
         <b>FirstName:</b> <span id = "FirstName"></span><br>
         <b>LastName:</b> <span id = "LastName"></span><br>
         <b>Category:</b> <span id = "Employee"></span><br>
      </div>
      <script>
         if (window.XMLHttpRequest) {// code for IE7+, Firefox, Chrome, Opera, Safari
            xmlhttp = new XMLHttpRequest();
         } else {// code for IE6, IE5
            xmlhttp = new ActiveXObject("Microsoft.XMLHTTP");
         }
         xmlhttp.open("GET","/dom/node.xml",false);
         xmlhttp.send();
         xmlDoc = xmlhttp.responseXML;

         document.getElementById("FirstName").innerHTML = 
         xmlDoc.getElementsByTagName("FirstName")[0].childNodes[0].nodeValue;
         document.getElementById("LastName").innerHTML = 
         xmlDoc.getElementsByTagName("LastName")[0].childNodes[0].nodeValue;
         document.getElementById("Employee").innerHTML = 
         xmlDoc.getElementsByTagName("Employee")[0].attributes[0].nodeValue;
      </script>
   </body>
</html>
```

*   在上面的示例中，我们正在访问节点 `FirstName`、`LastName` 和 `Employee` 的信息。
*   `xmlDoc.getElementsByTagName("FirstName")[0].childNodes[0].nodeValue;` 此行使用 `getElementsByTagName()` 方法访问子节点 `FirstName` 的值。
*   `xmlDoc.getElementsByTagName("Employee")[0].attributes[0].nodeValue;` 此行使用 `getElementsByTagName()` 方法访问节点 `Employee` 的属性值。

## 遍历节点

[DOM 遍历](/dom/xml_dom_traversing.htm)一章中的示例对此进行了介绍。

## 浏览节点

[DOM 导航](/dom/xml_dom_navigation.htm)一章中的示例对此进行了介绍。