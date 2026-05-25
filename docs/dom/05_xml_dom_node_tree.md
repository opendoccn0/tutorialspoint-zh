# XML DOM - 节点树

* * *

在本章中，我们将研究 XML DOM*节点树。*在 XML 文档中，信息以层次结构维护；这种层次结构称为*节点树*。这种层次结构允许开发人员在树中导航以查找特定信息，从而允许节点访问。然后可以更新这些节点的内容。

节点树的结构从根元素开始，扩展到子元素，直到最低级别。

## 例子

下面的例子演示了一个简单的XML文档，其节点树结构如下图所示：

```
<?xml version = "1.0"?>
<Company>
   <Employee category = "Technical">
      <FirstName>Tanmay</FirstName>
      <LastName>Patil</LastName>
      <ContactNo>1234567890</ContactNo>
   </Employee>
   <Employee category = "Non-Technical">
      <FirstName>Taniya</FirstName>
      <LastName>Mishra</LastName>
      <ContactNo>1234667898</ContactNo>
   </Employee>
</Company>

```

从上面的例子中可以看出，其 DOM 的图形表示如下所示 -

![XML 节点树](img/c682a399bb51b2c2e9f0162c2a646957.png)

*   树的最顶层节点称为**根**。根节点是<Company> **，**它又包含<Employee> 的两个节点。这些节点称为子节点。

*   根节点 <Company> 的子节点 <Employee> 又由其自己的子节点 (<FirstName>、<LastName>、<ContactNo>) 组成。

*   两个子节点 <Employee> 具有属性值 Technical 和 Non-Technical，称为*属性节点*。

*   每个节点内的文本称为*文本节点*。