# XSLT <选择>

* * *

<xsl:choose> 标记与 <xsl:otherwise> 和 <xsl:when> 元素结合指定对节点内容的多个条件测试。

## 宣言

**以下是<xsl:choose>**元素的语法声明。

```
<xsl:choose >
</xsl:choose>

```

## 元素

| 出现次数 | 无限 |
| **父元素** | xsl:属性、xsl:注释、xsl:复制、xsl:元素、xsl:后备、xsl:for-each、xsl:if、xsl:消息、xsl:otherwise、xsl:param、xsl:处理指令、xsl:模板、xsl:variable、xsl:when、xsl:with-param、输出​​元素 |
| **子元素** | xsl:否则，xsl:当 |

## 演示示例

此示例通过迭代每个学生来创建一个 <student> 元素及其属性**rollno**及其子元素 <firstname>、<lastname>、<nickname> 和 <marks>的表。它检查然后打印成绩详细信息。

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
                  <th>Grade</th> 
               </tr> 

               <xsl:for-each select = "class/student"> 

                  <tr> 
                     <td><xsl:value-of select = "@rollno"/></td> 
                     <td><xsl:value-of select = "firstname"/></td> 
                     <td><xsl:value-of select = "lastname"/></td> 
                     <td><xsl:value-of select = "nickname"/></td> 
                     <td><xsl:value-of select = "marks"/></td> 

                     <td> 
                        <xsl:choose> 
                           <xsl:when test = "marks > 90"> 
                              High 
                           </xsl:when> 

                           <xsl:when test = "marks > 85"> 
                              Medium 
                           </xsl:when> 

                           <xsl:otherwise> 
                              Low 
                           </xsl:otherwise> 
                        </xsl:choose> 
                     </td> 
                  </tr> 
               </xsl:for-each> 
            </table> 
         </body> 
      </html> 
   </xsl:template>  
</xsl:stylesheet>

```

## 输出

![格式化选择输出](img/3d965214277328df4c534627aba9a848.png)