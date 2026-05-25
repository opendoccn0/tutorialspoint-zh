# SpecFlow - 创建第一个测试

* * *

我们现在将在类库中创建一个文件，用于执行两个数字的减法。

```
using System;
namespace ClassLibrary2 {
   public class Class1 {
      public int Number1 { get; set; }
      public int Number2 { get; set; }
      public int Subtraction(){
         return Number1 - Number2;
      }
   }
}

```

## 特征文件实现

![文件实施](img/ea8e5aec8e25dbd370c61127a614869e.png)

## 步骤定义文件实施

上述Feature文件对应的Step Definition文件，以及使用Class1来执行减法。

```
using ClassLibrary2;
using FluentAssertions;
using TechTalk.SpecFlow;
namespace SpecFlowCalculator.Specs.Steps { 
[Binding]
   public sealed class CalculatorStepDefinitions {
      private readonly ScenarioContext _scenarioContext;

      //instantiating Class1
      private readonly Class1 _calculator = new Class1();
      private int _result;
      public CalculatorStepDefinitions(ScenarioContext scenarioContext) {
         _scenarioContext = scenarioContext;
      }
      [Given("the first number is (.*)")]
      public void GivenTheFirstNumberIs(int number){
         _calculator.Number1 = number;
      }
      [Given("the second number is (.*)")]
      public void GivenTheSecondNumberIs(int number){
         _calculator.Number2 = number;
      }
      [When("the two numbers are subtracted")]
      public void WhenTheTwoNumbersAreSubtracted(){
         _result = _calculator.Subtraction();
      }
      [Then("the result should be (.*)")]
      public void ThenTheResultShouldBe(int result){
         _result.Should().Be(result);
      }
   }
}

```

## 执行测试

**构建上述解决方案，然后从Test → Test Explorer**获取构建成功消息后执行测试。

选择**SpecFlowProject1**功能并单击**“在视图中运行所有测试”**。

![规格流项目](img/4dcaa5f9b14767d1a0811977c4b941d8.png)

结果显示为**1 Passed**以及执行持续时间。单击选项**打开此结果的附加输出**以获取结果详细信息。

![执行时间](img/2d03583b438ce57d4677c224649e7537.png)

显示每个测试步骤的执行结果。

![执行结果](img/f0a5388575eb2fcb4600093db2cbfa5f.png)

功能文件中的所有步骤均与完成状态一起执行。此外，步骤定义文件中的相应方法也会显示执行持续时间。