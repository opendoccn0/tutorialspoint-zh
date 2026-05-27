# 使用 JavaScript 进行 TypeORM

`TypeORM`支持的默认语言是`TypeScript`。由于`TypeScript`支持静态类型、类和装饰器，因此可以轻松定义实体及其属性。同时，在某些首选语言为JavaScript的项目中，`JavaScript`也是必需的。`TypeORM`还提供对 JavaScript 语言的全面支持。`TypeORM`支持`es5`和`es6`风格的 JavaScript。

在本章中，让我们学习如何使用 JavaScript `ES5` (ECMAScript 5) 编写 `TypeORM` 应用程序。

打开命令提示符并转到您的工作区。

```
cd /path/to/workspace/
```

运行以下命令来创建 `TypeORM` 项目。

```
typeorm init --name typeorm-javascript-student-app --database mysql
```

打开`package.json`文件以删除 typescript 引用。

### 原来的

```
{
   "name": "typeorm-javascript-student-app",
   "version": "0.0.1",
   "description": "Awesome project developed with TypeORM.",
   "devDependencies": {
      "ts-node": "3.3.0",
      "@types/node": "^8.0.29",
      "typescript": "3.3.3333"
   },
   "dependencies": {
      "typeorm": "0.2.24",
      "reflect-metadata": "^0.1.10",
      "mysql": "^2.14.1"
   },
   "scripts": {
      "start": "ts-node src/index.ts"
   }
}
```

### 更新

```
{
   "name": "typeorm-javascript-student-app",
   "version": "0.0.1",
   "description": "Awesome project developed with TypeORM.",
   "dependencies": {
      "typeorm": "0.2.24",
      "mysql": "^2.14.1"
   },
   "scripts": {
      "start": "node src/index.js"
   }
}
```

这里：

*   删除了依赖部分中的`devDependencies`部分和`typescript`相关包。
*   将启动脚本更改为指向 javascript 代码而不是 typescript 代码。

运行以下命令来安装必要的软件包。

```
npm install
```

删除`tsconfig.json`和`index.ts`文件。

删除实体文件夹中的`User.ts`文件，然后以 json 格式创建学生实体，`student.json`如下所示：

```
{
   "name": "Student",
   "columns": {
      "id": {
         "primary": true,
         "type": "int",
         "generated": true
      },
      "name": {
         "type": "varchar"
      },
      "age": {
         "type": "integer"
      }
   }
}
```

创建一个新文件`src/index.js`并输入以下代码：

```
var typeorm = require("typeorm");
var EntitySchema = typeorm.EntitySchema;

typeorm.createConnection({
   "type": "mysql",
   "host": "localhost",
   "port": 3306,
   "username": "root",
   "password": "123456",
   "database": "typeorm_test_db",
   "synchronize": true,
   "logging": false,
   entities: [
      new EntitySchema(require("./entity/student.json"))
   ]
})
.then(function(connection) {
   return connection.getRepository("Student");
})
.then(function(studentRepository) {
   var student = {
      name: "Student1",
      age: 18
   };
   return studentRepository.save(student)
      .then(function(savedStudent) {
         console.log("Student has been successfully saved: ", savedStudent);
         return studentRepository.find();
      })
      .then(function(students) {
         console.log("All students: ", students);
         return;
      })
      .catch(function(error) {
         console.log("Error: ", error);
         return;
      })
})
.catch(function(error) {
   console.log("Error: ", error)
   return;
});
```

这里：

除了下面提到的更改之外，我们使用了相同的 typeORM 方法：

*   使用`EntitySchema`配置学生实体。
*   使用 JavaScript Promise 概念（`then/catch/finally`）块。

现在，使用以下命令运行应用程序：

```
npm start
```

应用程序将学生信息插入数据库，然后获取数据库中的所有学生并将其显示在控制台中，如下所示：

```
> typeorm-javascript-student-app@0.0.1 start /path/to/workspace/typeorm-javascript-student-app

> node src/index.js

Student has been successfully saved: { name: 'Student1', age: 18, id: 1 }
All students: [ { id: 1, name: 'Student1', age: 18 } ]
```