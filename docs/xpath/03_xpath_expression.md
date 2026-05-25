# XPath - 表达式

* * *

XPath 表达式通常定义一种模式以选择一组节点。XSLT 使用这些模式来执行转换，或者 XPointer 使用这些模式来实现寻址目的。

XPath 规范指定了七种类型的节点，这些节点可以作为 XPath 表达式执行的输出。

*   根
*   元素
*   文本
*   属性
*   评论
*   加工说明
*   命名空间

XPath 使用路径表达式从 XML 文档中选择节点或节点列表。

以下是从 XML 文档中选择任何节点/节点列表的有用路径和表达式的列表。

| 编号 | 表达与描述 |
| 1 | **节点名称**选择具有给定名称“nodename”的所有节点 |
| 2 | **/**从根节点开始选择 |
| 3 | **//**选择从与选择匹配的当前节点开始 |
| 4 | **。**选择当前节点 |
| 5 | **..**选择当前节点的父节点 |
| 6 | **@**选择属性 |
| 7 | **学生**示例 - 选择名为“student”的所有节点 |
| 8 | **班级/学生**示例 - 选择属于班级子级的所有学生元素 |
| 9 | **//学生**选择所有学生元素，无论它们位于文档中的位置 |

## 例子

在此示例中，我们创建了一个示例 XML 文档 Students.xml 及其样式表文档**Students.xsl ，该文档使用各种 XSL 标记的****select**属性下的 XPath 表达式来获取卷号、名字、姓氏、昵称和标记的值每个学生节点。

### 学生.xml

```
<?xml version = "1.0"?>
<?xml-stylesheet type = "text/xsl" href = "students.xsl"?>
<class>
   <student rollno = "393">
      <firstname>Dinkar</firstname>
      <lastname>Kad</lastname>
      <nickname>Dinkar</nickname>
      <marks>85</marks>
   </student>
   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>Vinni</nickname>
      <marks>95</marks>
   </student>
   <student rollno = "593">
      <firstname>Jasvir</firstname>
      <lastname>Singh</lastname>
      <nickname>Jazz</nickname>
      <marks>90</marks>
   </student>
</class>

```

### 学生.xsl

```
<?xml version = "1.0" encoding = "UTF-8"?>
<xsl:stylesheet version = "1.0"
   xmlns:xsl = "http://www.w3.org/1999/XSL/Transform">  

   <xsl:template match = "/">
      <html>
         <body>
            <h2>Students</h2>
            <table border = "1">
               <tr bgcolor = "#9acd32">
                  <th>Roll No</th>
                  <th>First Name</th>
                  <th>Last Name</th>
                  <th>Nick Name</th>
                  <th>Marks</th>
               </tr>
               <xsl:for-each select = "class/student">
                  <tr>
                     <td> <xsl:value-of select = "@rollno"/></td>
                     <td><xsl:value-of select = "firstname"/></td>
                     <td><xsl:value-of select = "lastname"/></td>
                     <td><xsl:value-of select = "nickname"/></td>
                     <td><xsl:value-of select = "marks"/></td>
                  </tr>
               </xsl:for-each>
            </table>
         </body>
      </html>
   </xsl:template>

</xsl:stylesheet>

```

### 验证输出

![XPath 表达式输出](img/e069b5066cf9d7c58996ffdd76b9a684.png)