# XSLT <导入>

* * *

<xsl:import> 标签将一个样式表的内容导入到另一个样式表中。导入样式表比导入样式表具有更高的优先级。

## 宣言

**以下是<xsl:import>**元素的语法声明。

```
<xsl:import href = "uri"> 
</xsl:import>

```

## 属性

| 先生编号 | 名称和描述 |
| 1. | **链接地址**用于传递要导入的xslt样式表的路径。 |

## 元素

| **出现次数** | 无限 |
| **父元素** | xsl:样式表、xsl:转换 |
| **子元素** | 没有任何 |

## 演示示例

此示例通过迭代每个学生来创建一个 <student> 元素及其属性**rollno**及其子元素 <firstname>、<lastname>、<nickname> 和 <marks>的列表。这里我们创建了两个xsl样式表，其中students_imports.xsl样式表导入students.xsl并且students.xml链接到students_imports.xsl。

**学生.xml**

```
<?xml version = "1.0"?> 
<?xml-stylesheet type = "text/xsl" href = "students_imports.xsl"?> 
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

**学生.xsl**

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
                     <td><xsl:value-of select = "@rollno"/></td> 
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

**学生导入.xsl**

```
<?xml version = "1.0" encoding = "UTF-8"?> 
<xsl:stylesheet version = "1.0" 
   xmlns:xsl = "http://www.w3.org/1999/XSL/Transform">  
   <xsl:import href = "students.xsl"/>  
   <xsl:template match = "/"> 
      <xsl:apply-imports/> 
   </xsl:template>  
</xsl:stylesheet> 

```

## 输出

![格式化导入模板输出](img/ac5e0b431c9c0f33bab1ffffd3df72b1.png)