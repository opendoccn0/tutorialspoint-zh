# XPath - 轴

* * *

由于位置路径使用绝对或相对路径定义节点的位置，因此轴用于通过元素的关系（如**父元素、子元素、兄弟元素**等）来标识元素。轴之所以如此命名，是因为它们指的是元素相对于元素所在的轴。元素。

以下是各种轴值的列表。

| 编号 | 轴和描述 |
| 1 | **祖先**表示当前节点的祖先，包括父节点直到根节点。 |
| 2 | **祖先或自我**代表当前节点及其祖先。 |
| 3 | **属性**代表当前节点的属性。 |
| 4 | **孩子**代表当前节点的子节点。 |
| 5 | **后裔**代表当前节点的后代。后代包括该节点的子节点直至叶节点（不再有子节点）。 |
| 6 | **后代或自己**代表当前节点及其后代。 |
| 7 | **下列的**表示当前节点之后的所有节点。 |
| 8 | **跟随兄弟姐妹**表示上下文节点的以下同级节点。兄弟节点与当前节点处于同一级别并共享其父节点。 |
| 9 | **名称空间**表示当前节点的命名空间。 |
| 10 | **家长**代表当前节点的父节点。 |
| 11 | **前**表示当前节点之前（即在其开始标记之前）的所有节点。 |
| 12 | **自己**代表当前节点。 |

以下是有关轴使用的一些示例。

**名字**- 选择与学生节点相关的名字。

```
<p><xsl:value-of select = "firstname"/></p>
<xsl:value-of select = "/class/student/preceding-sibling::comment()"/>

```

## 例子

在此示例中，我们创建了一个示例 XML 文档**Students.xml**及其使用 XPath 表达式的样式表文档**Students.xsl 。**

以下是使用的示例 XML。

### 学生.xml

```
<?xml version = "1.0"?>
<?xml-stylesheet type = "text/xsl" href = "students.xsl"?>
<class>
   <!-- Comment: This is a list of student -->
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

   <xsl:template match = "/" >
      <html>
         <body>  
            <xsl:value-of select = "/class/student/preceding-sibling::comment()"/>
            <br/>
            <xsl:text>First Student: </xsl:text>
            <xsl:value-of select = "/class/student/child::firstname" />    
         </body>
      </html>
   </xsl:template>
</xsl:stylesheet>

```

### 验证输出

![XPath 轴](img/ac1aeaceb881e187971efb75e76c5b76.png)