# TypeORM - 查询操作

* * *

数据操作用于管理和查看数据。本节介绍如何使用 `QueryBuilder` 访问数据库查询，例如插入、更新、选择和删除查询。我们来一一详细了解一下。

## 构建插入查询

让我们创建一个 `Customer` 实体，如下所示 -

### `Customer.ts`

```typescript
import {Entity, PrimaryGeneratedColumn, Column} from "typeorm"; 
@Entity() 
export class Customer {       

   @PrimaryGeneratedColumn() 
   id: number; 

   @Column() 
   name: string; 

   @Column() 
   age: number; 
}
```

让我们在 `index.ts` 中添加以下更改，如下所示 -

### `index.ts`

```typescript
import "reflect-metadata"; 
import {createConnection} from "typeorm"; 
import {Customer} from "./entity/Customer"; 
import {getConnection} from "typeorm"; 

createConnection().then(async connection => { 
   await getConnection().createQueryBuilder()   .insert() 
      .into(Customer)  
      .values([ { name: "Adam",age:11}, 
         { name: "David",age:12} ]) .execute(); 
}).catch(error => console.log(error));
```

现在，使用以下命令启动您的应用程序 -

```bash
npm start
```

### 输出

您可以在屏幕上看到以下输出 -

![已插入数据](img/588468d33fb101ce86551f7fcd20b3c1.png)

现在打开您的 mysql 服务器，插入两个字段的表，如下所示 -

![已插入表](img/3580fff85ff52267ca6412e896b3bca1.png)

## 构建更新查询

上一节，我们插入了两行数据。让我们检查一下更新查询是如何工作的。在 `index.ts` 中添加以下更改，如下所示 -

```typescript
import "reflect-metadata"; 
import {createConnection} from "typeorm"; 
import {Customer} from "./entity/Customer"; 
import {getConnection} from "typeorm";

createConnection().then(async connection => { 

await getConnection()         
   .createQueryBuilder() .update(Customer) 
   .set({ name: "Michael" }) .where("id = :id", { id: 1 }) .execute(); 
   console.log("data updated"); 

}).catch(error => console.log(error));
```

现在，使用以下命令启动您的应用程序 -

```bash
npm start
```

您可以在屏幕上看到以下输出 -

![数据更新](img/13a6041c64795fd170e0eaeda4eec266.png)

Mysql表修改如下：

![MySQL表](img/7abdc99f21cd868c561740ca24c37d4c.png)

## 构建选择查询

`select` 查询用于显示表中的记录。让我们在 `index.ts` 中添加以下代码，如下所示 -

### `index.ts`

```typescript
import "reflect-metadata"; 
import {createConnection} from "typeorm"; 
import {Customer} from "./entity/Customer"; 

createConnection().then(async connection => { 

   console.log("Display records from Customer table..."); 
   const cus = new Customer();

   console.log("Loading customers from the database..."); 
   const customers = await connection.manager.find(Customer); console.log("Loaded users: ", customers); 
}).catch(error => console.log(error));
```

您可以在屏幕上看到以下输出 -

![输出](img/4591bbb566f43ce1a07942d8fa0ec6d5.png)

### 其中表达式

让我们在查询中添加 `where` 表达式来过滤客户。示例代码如下 -

```typescript
import "reflect-metadata"; 
import {createConnection} from "typeorm"; 
import {Customer} from "./entity/Customer"; 
import {getConnection} from "typeorm";

createConnection().then(async connection => { 
   const customer = await getConnection() .createQueryBuilder() .select("cus") 
   .from(Customer, "cus") .where("cus.id = :id", { id: 1 }) .getOne(); 

   console.log(customer); 
})
.catch(error => console.log(error));
```

上面的程序将返回第一条 `id` 记录。您可以在屏幕上看到以下输出，

![第一个 ID 记录](img/585b163be6673ea2b63b02c1fbac182b.png)

同样，你也可以尝试其他的表达方式。

## 构建删除查询

最后一部分，我们插入、更新和选择数据。让我们检查一下删除查询是如何工作的。在 `index.ts` 中添加以下更改，如下所示 -

```typescript
import "reflect-metadata"; 
import {createConnection} from "typeorm"; 
import {Customer} from "./entity/Customer"; 
import {getConnection} from "typeorm"; 

createConnection().then(async connection => { 
   await getConnection() .createQueryBuilder() 
   .delete() 
   .from(Customer) 
   .where("id = :id", { id: 1 }) .execute();
console.log("data deleted"); }).catch(error => console.log(error));
```

您可以在屏幕上看到以下输出 -

![屏幕输出](img/2d82cc7a6e01c2e518d03ffea8d86656.png)

你的 mysql 表被修改如下 -

![Mysql表被修改](img/031ddc05bce102931cb50bb42f5cbbb0.png)