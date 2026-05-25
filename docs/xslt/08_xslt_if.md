# XSLT <如果>

* * *

<xsl:if> 标记指定针对节点内容的条件测试。

## 宣言

**以下是<xsl:if>**元素的语法声明。

```
<xsl:if 
  test = boolean-expression > 
</xsl:if> 

```

## 属性

| 先生编号 | 名称和描述 |
| 1 | **测试**要测试的 xml 数据中的条件。 |

## 元素

| 出现次数 | 无限 |
| **父元素** | xsl:属性、xsl:注释、xsl:复制、xsl:元素、xsl:后备、xsl:for-each、xsl:if、xsl:消息、xsl:otherwise、xsl:param、xsl:处理指令、xsl:模板、xsl:variable、xsl:when、xsl:with-param、输出​​元素 |
| **子元素** | xsl:应用模板、xsl:属性、xsl:调用模板、xsl:选择、xsl:注释、xsl:复制、xsl:复制、xsl:元素、xsl:for-each、xsl:if、xsl:处理指令、xsl:text、xsl:value-of、xsl:variable、输出元素 |

## 演示示例

此示例通过迭代每个学生来创建一个 <student> 元素及其属性**rollno**及其子元素 <firstname>、<lastname>、<nickname> 和 <marks>的表。它检查分数是否大于 90，然后打印学生的详细信息。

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

                  <xsl:if test = "marks > 90"> 
                     <tr> 
                        <td><xsl:value-of select = "@rollno"/></td> 
                        <td><xsl:value-of select = "firstname"/></td> 
                        <td><xsl:value-of select = "lastname"/></td> 
                        <td><xsl:value-of select = "nickname"/></td> 
                        <td><xsl:value-of select = "marks"/></td> 
                     </tr> 
                  </xsl:if> 
               </xsl:for-each> 

            </table> 
         </body> 
      </html> 
   </xsl:template>  
</xsl:stylesheet>

```

## 输出

![格式化 IF 输出](img/59767700940dbc2e02ec5c85999f395e.png)