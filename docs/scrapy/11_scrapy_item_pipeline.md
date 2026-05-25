# Scrapy - 项目管道

* * *

### 描述

**物料管道**是一种处理报废物料的方法。当一个项目被发送到项目管道时，它会被蜘蛛抓取并使用多个按顺序执行的组件进行处理。

每当收到物品时，它都会决定以下任一操作 -

*   继续处理该项目。
*   将其从管道中丢弃。
*   停止处理该项目。

项目管道通常用于以下目的 -

*   将抓取的项目存储在数据库中。
*   如果收到的项目是重复的，那么它将丢弃重复的项目。
*   它将检查该项目是否包含目标字段。
*   清除 HTML 数据。

## 句法

您可以使用以下方法编写项目管道 -

```
process_item(self, item, spider) 

```

上述方法包含以下参数 -

*   Item（项目对象或字典）- 它指定抓取的项目。
*   Spider (spider object) - 刮擦物品的蜘蛛。

您可以使用下表中给出的其他方法 -

| 先生编号 | 方法及说明 | 参数 |
| 1 | **open_spider（*自身，蜘蛛*）**打开spider时选择它。 | Spider（蜘蛛对象）- 它指的是被打开的蜘蛛。 |
| 2 | **close_spider（*自身，蜘蛛*）**当蜘蛛关闭时选择它。 | Spider（蜘蛛对象）- 它指的是被关闭的蜘蛛。 |
| 3 | **from_crawler( *cls, 爬虫*)**借助爬虫，管道可以访问Scrapy的信号和设置等核心组件。 | crawler（Crawler对象）-它指的是使用此管道的爬虫。 |

## 例子

以下是不同概念中使用的项目管道的示例。

### 丢弃没有标签的物品

在以下代码中，管道平衡那些不包含增值税的商品的*（价格）属性**（excludes_vat 属性）*，并忽略那些没有价格标签的商品 -

```
from Scrapy.exceptions import DropItem  
class PricePipeline(object): 
   vat = 2.25 

   def process_item(self, item, spider): 
      if item['price']: 
         if item['excludes_vat']: 
            item['price'] = item['price'] * self.vat 
            return item 
         else: 
            raise DropItem("Missing price in %s" % item) 

```

### 将项目写入 JSON 文件

以下代码会将所有蜘蛛抓取的所有项目存储到单个**items.jl**文件中，该文件每行包含一个 JSON 格式的序列化形式的项目。代码中使用JsonWriterPipeline类**来**展示如何编写项目管道 -

```
import json  

class JsonWriterPipeline(object): 
   def __init__(self): 
      self.file = open('items.jl', 'wb') 

   def process_item(self, item, spider): 
      line = json.dumps(dict(item)) + "\n" 
      self.file.write(line) 
      return item

```

### 将项目写入 MongoDB

您可以在Scrapy设置中指定MongoDB地址和数据库名称，并且MongoDB集合可以以项目类命名。以下代码描述了如何使用**from_crawler()**方法正确收集资源 -

```
import pymongo  

class MongoPipeline(object):  
   collection_name = 'Scrapy_list' 

   def __init__(self, mongo_uri, mongo_db): 
      self.mongo_uri = mongo_uri 
      self.mongo_db = mongo_db 

   @classmethod 
   def from_crawler(cls, crawler): 
      return cls( 
         mongo_uri = crawler.settings.get('MONGO_URI'), 
         mongo_db = crawler.settings.get('MONGO_DB', 'lists') 
      ) 

   def open_spider(self, spider): 
      self.client = pymongo.MongoClient(self.mongo_uri) 
      self.db = self.client[self.mongo_db] 

   def close_spider(self, spider): 
      self.client.close() 

   def process_item(self, item, spider): 
      self.db[self.collection_name].insert(dict(item)) 
      return item

```

### 复制过滤器

过滤器将检查重复的项目，并删除已处理的项目。在下面的代码中，我们为我们的项目使用了唯一的 id，但是蜘蛛返回了许多具有相同 id 的项目 -

```
from scrapy.exceptions import DropItem  

class DuplicatesPipeline(object):  
   def __init__(self): 
      self.ids_seen = set() 

   def process_item(self, item, spider): 
      if item['id'] in self.ids_seen: 
         raise DropItem("Repeated items found: %s" % item) 
      else: 
         self.ids_seen.add(item['id']) 
         return item

```

### 激活项目管道

*您可以通过将其类添加到ITEM_PIPELINES*设置来激活项目管道组件，如以下代码所示。您可以按照类的运行顺序为它们分配整数值（顺序可以是值较低的类到值较高的类），并且值将在 0-1000 范围内。

```
ITEM_PIPELINES = {
   'myproject.pipelines.PricePipeline': 100,
   'myproject.pipelines.JsonWriterPipeline': 600,
}

```