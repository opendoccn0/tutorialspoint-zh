# EasyMock - 概述

* * *

## 什么是模拟？

模拟是一种单独测试类功能的方法。模拟不需要数据库连接或属性文件读取或文件服务器读取来测试功能。模拟对象对真实服务进行模拟。模拟对象返回与传递给它的某些虚拟输入相对应的虚拟数据。

## 易模拟

EasyMock 有助于无缝创建模拟对象。它使用 Java Reflection 为给定接口创建模拟对象。模拟对象只不过是实际实现的代理。考虑一个返回股票价格详细信息的股票服务的情况。在开发过程中，无法使用实际的库存服务来获取实时数据。所以我们需要一个库存服务的虚拟实现。正如其名称所示，EasyMock 可以非常轻松地完成相同的任务。

## EasyMock 的好处

*   **无需手写**- 无需自己编写模拟对象。

*   **重构安全**- 重命名接口方法名称或重新排序参数不会破坏测试代码，因为模拟是在运行时创建的。

*   **返回值支持**- 支持返回值。

*   **异常支持**- 支持异常。

*   **顺序检查支持**- 支持检查方法调用的顺序。

*   **注释支持**- 支持使用注释创建模拟。

## 例子

考虑以下代码片段。

```
package com.tutorialspoint.mock;

import java.util.ArrayList;
import java.util.List;
import org.EasyMock.EasyMock;

public class PortfolioTester {
   public static void main(String[] args){
      //Create a portfolio object which is to be tested		
      Portfolio portfolio = new Portfolio();

      //Creates a list of stocks to be added to the portfolio
      List<Stock> stocks = new ArrayList<Stock>();
      Stock googleStock = new Stock("1","Google", 10);
      Stock microsoftStock = new Stock("2","Microsoft",100);

      stocks.add(googleStock);
      stocks.add(microsoftStock);		

      //Create the mock object of stock service
      StockService stockServiceMock = EasyMock.createMock(StockService.class);

      // mock the behavior of stock service to return the value of various stocks
      EasyMock.expect(stockServiceMock.getPrice(googleStock)).andReturn(50.00);
      EasyMock.expect(stockServiceMock.getPrice(microsoftStock)).andReturn(1000.00);
      EasyMock.replay(stockServiceMock);

      //add stocks to the portfolio
      portfolio.setStocks(stocks);

      //set the stockService to the portfolio
      portfolio.setStockService(stockServiceMock);
      double marketValue = portfolio.getMarketValue();

      //verify the market value to be 
      //10*50.00 + 100* 1000.00 = 500.00 + 100000.00 = 100500
      System.out.println("Market value of the portfolio: "+ marketValue);
   }
}

```

让我们了解一下上面程序的重要概念。完整的代码可以在 ***第一个应用程序一***章中找到。

*   **投资组合**- 携带股票列表并使用股票价格和股票数量计算市场价值的对象。

*   **Stock** - 携带股票详细信息的对象，例如其 ID、名称、数量等。

*   **StockService** - 股票服务返回股票的当前价格。

*   **EasyMock.createMock(...)** - EasyMock 创建了库存服务的模拟。

*   **EasyMock.expect(...).andReturn(...)** - stockService 接口的 getPrice 方法的模拟实现。对于 googleStock，返回 50.00 作为价格。

*   **EasyMock.replay(...)** - EasyMock 准备 Mock 对象以使其可用于测试。

*   **portfolio.setStocks(...)** - 投资组合现在包含两只股票的列表。

*   **folio.setStockService(...)** - 将 stockService 模拟对象分配给投资组合。

*   **folio.getMarketValue()** - 投资组合使用模拟股票服务返回基于其股票的市场价值。