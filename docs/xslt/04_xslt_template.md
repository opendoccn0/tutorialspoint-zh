# XSLT <模板>

* * *

<xsl:template> 定义了一种重用模板的方法，以便为特定类型/上下文的节点生成所需的输出。

## 宣言

**以下是<xsl:template>**元素的语法声明。

```
<xsl:template 
   name = Qname 
   match = Pattern 
   priority = number 
   mode = QName >
</xsl:template>

```

## 属性

| 先生编号 | 名称和描述 |
| 1 | **姓名**要应用模板的元素的名称。 |
| 2 | **匹配**表示要应用模板的元素的模式。 |
| 3 | **优先事项**模板的优先级编号。在高优先级模板前面不考虑匹配低优先级模板。 |
| 4 | **模式**允许多次处理元素以每次产生不同的结果。 |

## 元素

| 出现次数 | 无限 |
| **父元素** | xsl:样式表、xsl:转换 |
| **子元素** | xsl：应用导入，xsl：应用模板，xsl：属性，xsl：调用模板，xsl：选择，xsl：注释，xsl：复制，xsl：复制，xsl：元素，xsl：后备，xsl： for-each、xsl:if、xsl:message、xsl:number、xsl:param、xsl:processing-instruction、xsl:text、xsl:value-of、xsl:variable、输出元素 |

## 演示示例

该模板规则具有识别 <student> 元素并以表格格式生成输出的模式。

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

**学生导入.xsl**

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

## 输出

![格式化输出](img/ac5e0b431c9c0f33bab1ffffd3df72b1.png)