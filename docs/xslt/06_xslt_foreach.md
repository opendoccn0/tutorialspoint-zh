# XSLT <对于每个>

* * *

<xsl:for-each> 标记为每个节点重复应用模板。

## 宣言

**以下是<xsl:for-each>**元素的语法声明

```
<xsl:for-each
   select = Expression >  
</xsl:for-each>

```

## 属性

| 先生编号 | 名称和描述 |
| 1 | **选择**要在当前上下文中计算的 XPath 表达式以确定要迭代的节点集。 |

## 元素

| 出现次数 | 无限 |
| **父元素** | xsl：属性、xsl：注释、xsl：复制、xsl：元素、xsl：后备、xsl：foreach、xsl：if、xsl：消息、xsl：否则、xsl：参数、xsl：处理指令、xsl：模板、xsl：变量、xsl:when、xsl:with-param、输出​​元素。 |
| **子元素** | xsl:apply-imports、xsl:apply-templates、xsl:attribute、xsl:call-template、xsl:choose、xsl:comment、xsl:copy、xsl:copy-of、xsl:element、xsl:fallback、xsl: for-each、xsl:if、xsl:message、xsl:number、xsl:processing-instruction、xsl:sort、xsl:text、xsl:value-of、xsl:variable。 |

## 演示示例

此示例通过迭代每个学生来创建一个 <student> 元素表，其属性为 rollno 及其子元素 <firstname>、<lastname>、<nickname> 和 <marks>。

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