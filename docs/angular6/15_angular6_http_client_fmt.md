# Angular 6 - Http 客户端

HttpClient 是在 Angular 6 中引入的，它将帮助我们获取外部数据、发布数据等。我们需要导入 http 模块才能使用 http 服务。让我们考虑一个例子来了解如何使用 http 服务。

## 开始使用 HTTP 服务

要开始使用 http 服务，我们需要在`app.module.ts`中导入模块，如下所示：

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { BrowserAnimationsModule } from '@angular/platform-browser/animations';
import { HttpClientModule } from '@angular/common/http';
import { AppComponent } from './app.component';
@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule,
      BrowserAnimationsModule,
      HttpClientModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

如果您看到突出显示的代码，则说明我们已从 `@angular/common/http` 导入了 `HttpClientModule`，并且同样的内容也添加到了 `imports` 数组中。

## 在 AppComponent 中使用 HTTP 客户端

现在让我们在`app.component.ts`中使用 http 客户端。

```typescript
import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   constructor(private http: HttpClient) { }
   ngOnInit() {
      this.http.get("http://jsonplaceholder.typicode.com/users").
      subscribe((data) ⇒ console.log(data))
   }
}
```

让我们理解上面突出显示的代码。我们需要导入 `HttpClient` 才能使用该服务，具体操作如下：

```typescript
import { HttpClient } from '@angular/common/http';
```

在类`AppComponent`中，创建了一个构造函数和 `Http` 类型的私有变量 `http`。要获取数据，我们需要使用 `http` 提供的 `get` API，如下所示：

```typescript
this.http.get();
```

它以要获取的 url 作为参数，如代码所示。

我们将使用测试 url - `https://jsonplaceholder.typicode.com/users` 来获取 json 数据。`subscribe` 将在控制台中记录输出，如浏览器中所示：

![地图的控制台输出](img/82ffd31e8033fc807e11a21adee3f4a8.png)

如果您看到，json 对象将显示在控制台中。这些对象也可以显示在浏览器中。

## 在浏览器中显示数据

对于要在浏览器中显示的对象，请更新`app.component.html`和`app.component.ts`中的代码，如下所示：

```typescript
import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   constructor(private http: HttpClient) { }
   httpdata;
   ngOnInit() {
      this.http.get("http://jsonplaceholder.typicode.com/users")
      .subscribe((data) => this.displaydata(data));     
   }
   displaydata(data) {this.httpdata = data;}
}
```

在`app.component.ts`中，使用 `subscribe` 方法，我们将调用 `displaydata` 方法并将获取的数据作为参数传递给它。

在 `displaydata` 方法中，我们将数据存储在变量 `httpdata` 中。数据通过 `httpdata` 变量显示在浏览器中，这是在`app.component.html`文件中完成的。

```html
<ul *ngFor = "let data of httpdata">
   <li>Name : {{data.name}} Address: {{data.address.city}}</li>
</ul>
```

json 对象如下：

```json
{
   "id": 1,
   "name": "Leanne Graham",
   "username": "Bret",
   "email": "Sincere@april.biz",
   "address": {
      "street": "Kulas Light",
      "suite": "Apt. 556",
      "city": "Gwenborough",
      "zipcode": "92998-3874",
      "geo": {
         "lat": "-37.3159",
         "lng": "81.1496"
      }
   },
   "phone": "1-770-736-8031 x56442",
   "website": "hildegard.org",
   "company": {
      "name": "Romaguera-Crona",
      "catchPhrase": "Multi-layered client-server neural-net",
      "bs": "harness real-time e-markets"
   }
}
```

该对象具有 `id`、`name`、`username`、`email` 和 `address` 等属性，内部包含 `street`、`city` 等以及与 `phone`、`website` 和 `company` 相关的其他详细信息。使用 `for` 循环，我们将在浏览器中显示名称和城市详细信息，如`app.component.html`文件中所示。

这就是浏览器中显示的方式：

![使用 For 循环名称城市详细信息](img/f39b97e78c106a5d1bfc729b8d44ab5d.png)

## 添加搜索参数

现在让我们添加搜索参数，它将根据特定数据进行过滤。我们需要根据传递的搜索参数获取数据。

以下是`app.component.html`和`app.component.ts`文件中所做的更改：

### app.component.ts

```typescript
import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})
export class AppComponent {
   constructor(private http: HttpClient) { }
   httpdata;
   name;
   searchparam = 2;
   ngOnInit() {
      this.http.get("http://jsonplaceholder.typicode.com/users?id="+this.searchparam)
      .subscribe((data) => this.displaydata(data));     
   }
   displaydata(data) {this.httpdata = data;}
}
```

对于 `get` API，我们将添加搜索参数 `id = this.searchparam`。`searchparam` 等于 2。我们需要 json 文件中 `id = 2` 的详细信息。

这就是浏览器的显示方式：

![欧文·豪厄尔](img/3fe707e421033767d3a8f3ed7ec95ba5.png)

我们在浏览器中控制台了数据，这些数据是从 `http` 接收的。浏览器控制台中也显示相同的内容。`id = 2` 的 json 中的名称将显示在浏览器中。