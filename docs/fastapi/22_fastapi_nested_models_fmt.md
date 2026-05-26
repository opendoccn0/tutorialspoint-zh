# FastAPI - 嵌套模型

**Pydantic**模型的每个属性都有一个类型。该类型可以是内置的 Python 类型或模型本身。因此，可以声明具有特定属性名称、类型和验证的嵌套 JSON“对象”。

## 例子

在下面的示例中，我们构建一个客户模型，其中一个属性作为产品模型类。产品模型又具有供应商类别的属性。

```python
from typing import Tuple
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class supplier(BaseModel):
   supplierID:int
   supplierName:str
class product(BaseModel):
   productID:int
   prodname:str
   price:int
   supp:supplier
class customer(BaseModel):
   custID:int
   custname:str
   prod:Tuple[product]
```

以下 POST 操作装饰器将客户模型的对象呈现为服务器响应。

```python
@app.post('/invoice')
async def getInvoice(c1:customer):
   return c1
```

`swagger` UI 页面显示了三个模式的存在，对应于三个 `BaseModel` 类。

![FastAPI 嵌套模型](img/cfdfd0ad0de74e16f89df95ac5a967af.png)

展开以显示所有节点时的客户模式如下所示 -

![FastAPI 嵌套模型](img/6a6f97c2146947cc2b84c9375abba3ed.png)

`“/invoice”`路由的示例响应应如下所示 -

```json
{
   "custID": 1,
   "custname": "Jay",
   "prod": [
      {
         "productID": 1,
         "prodname": "LAPTOP",
         "price": 40000,
         "supp": {
            "supplierID": 1,
            "supplierName": "Dell"
         }
      }
   ]
}
```