# Yii - 查询生成器

* * *

查询生成器允许您以编程方式创建 SQL 查询。查询生成器可帮助您编写更具可读性的 SQL 相关代码。

要使用查询生成器，您应该按照以下步骤操作 -

*   构建一个 yii\db\Query 对象。
*   执行查询方法。

要构建**yii\db\Query**对象，您应该调用不同的查询构建器函数来定义 SQL 查询的不同部分。

**步骤 1** - 要显示查询生成器的典型用法，请以此方式修改**actionTestDb方法。**

```
public function actionTestDb() {
   //generates "SELECT id, name, email FROM user WHERE name = 'User10';"
   $user = (new \yii\db\Query())
      ->select(['id', 'name', 'email'])
      ->from('user')
      ->where(['name' => 'User10'])
      ->one();
   var_dump($user);
}

```

**步骤 2** - 转到**http://localhost:8080/index.php?r=site/test-db**，您将看到以下输出。

![查询生成器](img/873ca9b3fa1bf1eae1bc7a441fcf2c65.png)

## 其中()函数

where **()**函数定义查询的 WHERE 片段。要指定**WHERE**条件，可以使用三种格式。

*   **字符串格式**- 'name = User10'

*   **哈希格式**- ['name' => 'User10', 'email => user10@gmail.com']

*   **运算符格式**- ['like', 'name', 'User']

### 字符串格式示例

```
public function actionTestDb() {
   $user = (new \yii\db\Query())
      ->select(['id', 'name', 'email'])
      ->from('user')
      ->where('name = :name', [':name' => 'User11'])
      ->one();
   var_dump($user);
}

```

以下将是输出。

![字符串格式示例输出](img/74cdeff9509d51b8276cca809c93ae24.png)

### 哈希格式示例

```
public function actionTestDb() {
   $user = (new \yii\db\Query())
      ->select(['id', 'name', 'email'])
      ->from('user')
      ->where([
         'name' => 'User5',
         'email' => 'user5@gmail.com'
      ])
      ->one();
   var_dump($user);
}

```

以下将是输出。

![哈希格式示例输出](img/81179f6ef288fa91a6fb2c810331d1f0.png)

运算符格式允许您按以下格式定义任意条件 -

```
[operator, operand1, operand2]

```

运算符可以是 -

*   **and** - ['and', 'id = 1', 'id = 2'] 将生成 id = 1 AND id = 2 或：类似于 and 运算符

*   **Between** - [' Between', 'id', 1, 15] 将生成 1 AND 15 之间的 id

*   **not Between** - 类似于 Between 运算符，但 BETWEEN 被替换为 NOT BETWEEN

*   **in** - ['in', 'id', [5,10,15]] 将生成 id IN (5,10,15)

*   **not in** - 与 in 运算符类似，但 IN 被替换为 NOT IN

*   **like** - ['like', 'name', 'user'] 将生成名称 LIKE '%user%'

*   **or like** - 类似于like运算符，但OR用于分割LIKE谓词

*   **not like** - 类似于like操作符，但LIKE被替换为NOT LIKE

*   **or not like** - 类似于 not like 运算符，但 OR 用于连接 NOT LIKE 谓词

*   **存在**- 需要一个操作数，该操作数必须是 yii\db\Query 类的实例

*   **不存在**- 类似于存在运算符，但构建一个 NOT EXISTS（子查询）表达式

*   **<、<=、>、>=**或任何其他 DB 运算符：['<', 'id', 10] 将生成 id<10

### 运算符格式示例

```
public function actionTestDb() {
   $users = (new \yii\db\Query())
      ->select(['id', 'name', 'email'])
      ->from('user')
      ->where(['between', 'id', 5, 7])
      ->all();
   var_dump($users);
}

```

以下将是输出。

![运算符格式示例输出](img/d2df490b94b866edff8e39aca3455651.png)

## OrderBy() 函数

orderBy **()**函数定义 ORDER BY 片段。

**示例**-

```
public function actionTestDb() {
   $users = (new \yii\db\Query())
      ->select(['id', 'name', 'email'])
      ->from('user')
      ->orderBy('name DESC')
      ->all();
   var_dump($users);
}

```

以下将是输出。

![OrderBy 函数示例输出](img/8519993213ceaa91768eb92297b5e526.png)

## groupBy() 函数

groupBy **()**函数定义 GROUP BY 片段，而**having()**方法指定 HAVING 片段。

**示例**-

```
public function actionTestDb() {
   $users = (new \yii\db\Query())
      ->select(['id', 'name', 'email'])
      ->from('user')
      ->groupBy('name')
      ->having('id < 5')
      ->all();
   var_dump($users);
}

```

以下将是输出。

![groupBy 函数示例输出](img/39314845d50c28276e48361be25053c2.png)

limit **()**和**offset()**方法定义**LIMIT**和**OFFSET**片段。

**示例**-

```
public function actionTestDb() {
   $users = (new \yii\db\Query())
      ->select(['id', 'name', 'email'])
      ->from('user')
      ->limit(5)
      ->offset(5)
      ->all();
   var_dump($users);
}

```

您可以看到以下输出 -

![限制偏移碎片](img/617dde04030e74751a5f799ca467b764.png)

yii **\db\Query**类提供了一组用于不同目的的方法 -

*   **all()** - 返回名称-值对的行数组。

*   **one()** - 返回第一行。

*   **column()** - 返回第一列。

*   **scalar()** - 从结果的第一行和第一列返回标量值。

*   **contains()** - 返回一个值，指示查询是否包含任何结果

*   **count()**返回 COUNT 查询的结果

*   **其他聚合查询方法**- 包括 sum($q)、average($q)、max($q)、min($q)。$q 参数可以是列名或数据库表达式。