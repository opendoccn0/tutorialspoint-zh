# Angular 4 - 材质

**材料**为您的项目提供了许多内置模块。自动完成、日期选择器、滑块、菜单、网格和工具栏等功能可与 Angular 4 中的材质一起使用。

要使用材料，我们需要导入包。Angular 2 也具有上述所有功能，但它们可作为 `@angular/core` 模块的一部分使用。Angular 4 提出了一个单独的模块 `@angular/materials`。这有助于用户导入所需的材料。

要开始使用材质，您需要安装两个包 - 材质和 cdk。材质组件依赖于动画模块来实现高级功能，因此您需要相同的动画包，即 `@angular/animations`。该软件包已在上一章中更新。

```bash
npm install --save @angular/material @angular/cdk
```

现在让我们看看 `package.json`。`@angular/material` 和 `@angular/cdk` 已安装。

```json
{
   "name": "angularstart",
   "version": "0.0.0",
   "license": "MIT",
   "scripts": {
      "ng": "ng",
      "start": "ng serve",
      "build": "ng build",
      "test": "ng test",
      "lint": "ng lint",
      "e2e": "ng e2e"
   },
   "private": true,
   "dependencies": {
      "@angular/animations": "^4.0.0",
      "@angular/cdk": "^2.0.0-beta.8",
      "@angular/common": "^4.0.0",
      "@angular/compiler": "^4.0.0",
      "@angular/core": "^4.0.0",
      "@angular/forms": "^4.0.0",
      "@angular/http": "^4.0.0",
      "@angular/material": "^2.0.0-beta.8",
      "@angular/platform-browser": "^4.0.0",
      "@angular/platform-browser-dynamic": "^4.0.0",
      "@angular/router": "^4.0.0",
      "core-js": "^2.4.1",
      "rxjs": "^5.1.0",
      "zone.js": "^0.8.4"
   },
   "devDependencies": {
      "@angular/cli": "1.2.0",
      "@angular/compiler-cli": "^4.0.0",
      "@angular/language-service": "^4.0.0",
      "@types/jasmine": "~2.5.53",
      "@types/jasminewd2": "~2.0.2",
      "@types/node": "~6.0.60",
      "codelyzer": "~3.0.1",
      "jasmine-core": "~2.6.2",
      "jasmine-spec-reporter": "~4.1.0",
      "karma": "~1.7.0",
      "karma-chrome-launcher": "~2.1.1",
      "karma-cli": "~1.0.1",
      "karma-coverage-istanbul-reporter": "^1.2.1",
      "karma-jasmine": "~1.1.0",
      "karma-jasmine-html-reporter": "^0.2.2",
      "protractor": "~5.1.2",
      "ts-node": "~3.0.4",
      "tslint": "~5.3.2",
      "typescript": "~2.3.3"
   }
}
```

我们突出显示了为处理材质而安装的软件包。

我们现在将导入父模块 - `app.module.ts` 中的模块，如下所示。

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';

import { BrowserAnimationsModule } from '@angular/platform-browser/animations';
import { MdButtonModule, MdMenuModule, MdSidenavModule } from '@angular/material';

import { FormsModule } from '@angular/forms';
import { AppComponent } from './app.component';

@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule,
      BrowserAnimationsModule,
      MdButtonModule,
      MdMenuModule,
      FormsModule,
      MdSidenavModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

在上面的文件中，我们从 `@angular/material` 导入了以下模块。

```typescript
import { MdButtonModule, MdMenuModule, MdSidenavModule } from '@angular/material';
```

`imports` 数组中也使用了相同的内容，如下所示：

```typescript
imports: [
   BrowserModule,
   BrowserAnimationsModule,
   MdButtonModule,
   MdMenuModule,
   FormsModule,
   MdSidenavModule
]
```

`app.component.ts` 如下所示：

```typescript
import { Component } from '@angular/core';

@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})

export class AppComponent {
   myData: Array<any>;
   constructor() {}
}
```

现在让我们在 `app.component.html` 中添加材质。

```html
<button md-button [mdMenuTriggerFor]="menu">Menu</button>
<md-menu #menu="mdMenu">
   <button md-menu-item>
      File
   </button>
   <button md-menu-item>
      Save As
   </button>
</md-menu>

<md-sidenav-container class="example-container">
   <md-sidenav #sidenav class="example-sidenav">
      Angular 4
   </md-sidenav>

   <div class="example-sidenav-content">
      <button type="button" md-button (click)="sidenav.open()">
         Open sidenav
      </button>
   </div>
</md-sidenav-container>
```

在上面的文件中，我们添加了 Menu 和 SideNav。

### 菜单

要添加菜单，请使用 `<md-menu></md-menu>`。`File` 和 `Save As` 项目将添加到 `md-menu` 下的按钮中。添加了一个主按钮 `Menu`。通过使用 `[mdMenuTriggerFor]="menu"` 并在 `<md-menu>` 中使用带有 `#` 的菜单来给 `<md-menu>` 提供相同的引用。

### 侧导航

要添加 sidenav，我们需要 `<md-sidenav-container></md-sidenav-container>`。`<md-sidenav></md-sidenav>` 作为子项添加到容器中。添加了另一个 `div`，它通过使用 `(click)="sidenav.open()"` 触发 sidenav。以下是浏览器中菜单和侧导航的显示：

![打开侧导航菜单](img/5c2ab3b4d667064493fc572b82096b69.png)

单击 `Open sidenav` 后，它会显示侧栏，如下所示：

![打开 Sidenav 侧栏](img/0c61e9867fb7d8088009d97a55c6328a.png)

单击菜单后，您将获得两个项目 `File` 和 `Save As`，如下所示：

![单击打开 Sidenav 显示项目](img/ecdb8bf6cc6c0a9430bca7ff9db58601.png)

现在让我们使用材质添加一个日期选择器。要添加日期选择器，我们需要导入显示日期选择器所需的模块。

在 `app.module.ts` 中，我们为日期选择器导入了以下模块，如下所示。

```typescript
import { BrowserModule } from '@angular/platform-browser';
import { NgModule } from '@angular/core';
import { BrowserAnimationsModule } from '@angular/platform-browser/animations';

import { MdDatepickerModule, MdInputModule, MdNativeDateModule } from '@angular/material';
import { FormsModule } from '@angular/forms';
import { AppComponent } from './app.component';

@NgModule({
   declarations: [
      AppComponent
   ],
   imports: [
      BrowserModule,
      BrowserAnimationsModule,
      FormsModule,
      MdDatepickerModule,
      MdInputModule,
      MdNativeDateModule
   ],
   providers: [],
   bootstrap: [AppComponent]
})
export class AppModule { }
```

在这里，我们导入了 `MdDatepickerModule`、`MdInputModule` 和 `MdNativeDateModule` 等模块。

现在，`app.component.ts` 如下所示：

```typescript
import { Component } from '@angular/core';
@Component({
   selector: 'app-root',
   templateUrl: './app.component.html',
   styleUrls: ['./app.component.css']
})

export class AppComponent {
   myData: Array<any>;
   constructor() {}
}
```

`app.component.html` 如下所示：

```html
<md-input-container>
   <input mdInput [mdDatepicker]="picker" placeholder="Choose a date">
   <button mdSuffix [mdDatepickerToggle]="picker"></button>
</md-input-container>

<md-datepicker #picker></md-datepicker>
```

这是日期选择器在浏览器中显示的方式：

![显示日期选择器](img/79ed8c20a462a16d7ca19dbb6479bf56.png)