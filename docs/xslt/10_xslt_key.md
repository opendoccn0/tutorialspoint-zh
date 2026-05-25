# XSLT <键>

* * *

<xsl:key> 标记元素指定分配给 XML 文档中特定元素的命名名称-值对。该键与 XPath 表达式中的 key() 函数一起使用，以访问 XML 文档中指定的元素。

## 宣言

**以下是<xsl:key>**元素的语法声明。

```
<xsl:key 
   name = QName 
   match = Pattern 
   use = Expression > 
</xsl:key>

```

## 属性

| 序列号 | 名称和描述 |
| 1 | **姓名**要使用的密钥的名称。 |
| 2 | **匹配**用于识别持有该密钥的节点的模式。 |
| 3 | **使用**XPath表达式来标识xml文档的节点值。 |

## 元素

| **出现次数** | 无限 |
| **父元素** | xsl:样式表 |
| **子元素** | 没有任何 |

## 演示示例

此示例通过迭代每个学生来创建一个 <student> 元素及其属性**rollno**及其子元素 <firstname>、<lastname>、<nickname> 和 <marks>的表。它检查键作为名字是否是学生的名字之一，然后打印学生的详细信息。

**学生.xml**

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

**学生.xsl**

```
<xsl:stylesheet version = "1.0" 
   xmlns:xsl = "http://www.w3.org/1999/XSL/Transform">
   <xsl:key name = "firstname-search" match = "student" use = "firstname"/> 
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

               <xsl:for-each select = "key('firstname-search', 'Dinkar')"> 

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

## 输出

![格式化按键输出](img/848fbb25482e960b8236837159ba9a38.png)