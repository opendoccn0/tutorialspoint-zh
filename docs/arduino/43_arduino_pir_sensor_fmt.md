# Arduino - PIR 传感器

PIR 传感器可让您感知运动。它们用于检测人类是否移入或移出传感器的范围。它们常见于家庭或企业使用的电器和小工具中。它们通常被称为 PIR、“被动红外”、“热电”或“红外运动”传感器。

以下是 PIR 传感器的优点 -
*   体积小
*   宽广的镜头范围
*   易于接口
*   便宜
*   低电量
*   便于使用
*   不要磨损

![被动红外传感器](img/259d1f3693ded29ebf13d8eadd8a1dd1.png)

PIR 由热释电传感器制成，这是一个圆形金属罐，中心有一个矩形晶体，可以检测红外辐射水平。所有物体都会发出低水平的辐射，物体越热，发出的辐射就越多。运动检测器中的传感器分为两半。这是为了检测运动（变化）而不是平均 IR 级别。两半相连，从而相互抵消。如果一半的人看到的红外辐射比另一半多或少，输出就会高或低摆动。

![被动红外](img/85b4a2bd7da3bf9831017bbce4f75b71.png)

PIR 具有可调节的设置，并在 3 针接地/输出/电源焊盘中安装了接头。

![PIR 可调节设置](img/36582ca7ac58db9ceb97e4b77e755f4e.png)

对于许多需要检测人员何时离开或进入该区域的基本项目或产品，PIR 传感器非常有用。请注意，PIR 不会告诉您周围的人数或他们与传感器的距离。镜头通常固定在一定距离处，有时会被家里的宠物所干扰。

## 所需组件

您将需要以下组件 -
*   1 × 面包板
*   1 × Arduino Uno R3
*   1 × PIR 传感器 (`MQ3`)

## 程序

按照电路图进行连接，如下图所示。

![PIR 传感器电路连接](img/d4cef3e9ef02b6e08e2890bfa9e29ab0.png)

## 草图

在计算机上打开 Arduino IDE 软件。使用 Arduino 语言进行编码将控制您的电路。单击“新建”打开一个新的草图文件。

![草图](img/120fca9ed5afad0e7f779417f4f01fb5.png)

## Arduino 代码

```
#define pirPin 2
int calibrationTime = 30;
long unsigned int lowIn;
long unsigned int pause = 5000;
boolean lockLow = true;
boolean takeLowTime;
int PIRValue = 0;

void setup() {
   Serial.begin(9600);
   pinMode(pirPin, INPUT);
}

void loop() {
   PIRSensor();
}

void PIRSensor() {
   if(digitalRead(pirPin) == HIGH) {
      if(lockLow) {
         PIRValue = 1;
         lockLow = false;
         Serial.println("Motion detected.");
         delay(50);
      }
      takeLowTime = true;
   }
   if(digitalRead(pirPin) == LOW) {
      if(takeLowTime){
         lowIn = millis();takeLowTime = false;
      }
      if(!lockLow && millis() - lowIn > pause) {
         PIRValue = 0;
         lockLow = true;
         Serial.println("Motion ended.");
         delay(50);
      }
   }
}
```

## 连接与调整

PIR 传感器具有三个端子 - `Vcc`、`OUT` 和 `GND`。按如下方式连接传感器 -
*   将 `+Vcc` 连接到 Arduino 板上的 `+5v`。
*   将 `OUT` 连接到 Arduino 板上的数字引脚 `2`。
*   将 `GND` 与 Arduino 上的 `GND` 连接。

您可以通过位于传感器板底部的两个可变电阻来调整传感器灵敏度和延迟时间。

![延迟时间调整](img/a27b112eb26a4a4e4b0a392ca4675bcb.png)

一旦传感器检测到任何运动，Arduino 将通过串行端口发送一条消息，表示检测到运动。PIR 感应运动会延迟一定时间以检查是否有新的运动。如果没有检测到运动，Arduino 将发送一条新消息，表明运动已结束。

## 结果

如果检测到运动，您将在串行端口上看到一条消息；当运动停止时，您将看到另一条消息。