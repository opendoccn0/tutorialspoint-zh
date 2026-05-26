# 模型视图控制器模式

模型视图控制器是最常用的设计模式。开发人员发现实现这种设计模式很容易。

以下是模型视图控制器的基本架构 -

![建筑学](img/bcc37c4207c73f677ca1a5389b5affa7.png)

现在让我们看看该结构是如何工作的。

## 模型

它由与数据库交互的纯应用程序逻辑组成。它包括向最终用户表示数据的所有信息。

## 看法

视图代表与最终用户交互的 HTML 文件。它向用户代表模型的数据。

## 控制器

它充当视图和模型之间的中介。它监听视图触发的事件并查询模型。

## Python代码

让我们考虑一个名为“Person”的基本对象并创建一个 MVC 设计模式。

`模型.py`

```python
import json

class Person(object):
   def __init__(self, first_name = None, last_name = None):
      self.first_name = first_name
      self.last_name = last_name
   #returns Person name, ex: John Doe
   def name(self):
      return ("%s %s" % (self.first_name,self.last_name))

   @classmethod
   #returns all people inside db.txt as list of Person objects
   def getAll(self):
      database = open('db.txt', 'r')
      result = []
      json_list = json.loads(database.read())
      for item in json_list:
         item = json.loads(item)
         person = Person(item['first_name'], item['last_name'])
         result.append(person)
      return result
```

它调用一个方法，该方法获取数据库中 `Person` 表的所有记录。记录以 JSON 格式呈现。

### 看法

它显示模型中获取的所有记录。视图从不与模型交互；控制器完成这项工作（与模型和视图通信）。

```python
from model import Person
def showAllView(list):
   print 'In our db we have %i users. Here they are:' % len(list)
   for item in list:
      print item.name()
def startView():
   print 'MVC - the simplest example'
   print 'Do you want to see everyone in my db?[y/n]'
def endView():
   print 'Goodbye!'
```

### 控制器

控制器通过 `getAll()` 方法与模型交互，该方法获取显示给最终用户的所有记录。

```python
from model import Person
import view

def showAll():
   #gets list of all Person objects
   people_in_db = Person.getAll()
   #calls view
   return view.showAllView(people_in_db)

def start():
   view.startView()
   input = raw_input()
   if input == 'y':
      return showAll()
   else:
      return view.endView()

if __name__ == "__main__":
   #running controller function
   start()
```