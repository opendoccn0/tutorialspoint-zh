# Spring Boot - 调度

* * *

调度是在特定时间段内执行任务的过程。Spring Boot 为在 Spring 应用程序上编写调度程序提供了良好的支持。

## Java Cron 表达式

Java Cron 表达式用于配置 CronTrigger 的实例，CronTrigger 是 org.quartz.Trigger 的子类。有关 Java cron 表达式的更多信息，您可以参考此链接 -

[https://docs.oracle.com/cd/E12058_01/doc/doc.1014/e12030/cron_expressions.htm](https://docs.oracle.com/cd/E12058_01/doc/doc.1014/e12030/cron_expressions.htm)

@EnableScheduling 注释用于为您的应用程序启用调度程序。应将此注释添加到主 Spring Boot 应用程序类文件中。

```
@SpringBootApplication
@EnableScheduling

public class DemoApplication {
   public static void main(String[] args) {
      SpringApplication.run(DemoApplication.class, args);
   }
}

```

@Scheduled 注解用于在特定时间段触发调度程序。

```
@Scheduled(cron = "0 * 9 * * ?")
public void cronJobSch() throws Exception {
}

```

以下示例代码展示了如何从每天上午 9:00 开始到上午 9:59 结束，每分钟执行一次任务

```
package com.tutorialspoint.demo.scheduler;

import java.text.SimpleDateFormat;
import java.util.Date;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

@Component
public class Scheduler {
   @Scheduled(cron = "0 * 9 * * ?")
   public void cronJobSch() {
      SimpleDateFormat sdf = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss.SSS");
      Date now = new Date();
      String strDate = sdf.format(now);
      System.out.println("Java cron job expression:: " + strDate);
   }
}

```

以下屏幕截图显示了应用程序如何在 09:03:23 启动，以及从该时间起每隔一分钟执行 cron 作业调度程序任务的情况。

![cron 作业调度程序](img/c7d411fe31d57298e912d2873a4b9d3c.png)

## 固定利率

固定速率调度程序用于在特定时间执行任务。它不等待上一个任务完成。这些值应以毫秒为单位。示例代码如下所示 -

```
@Scheduled(fixedRate = 1000)
public void fixedRateSch() { 
}

```

这里显示了从应用程序启动后每秒执行任务的示例代码 -

```
package com.tutorialspoint.demo.scheduler;

import java.text.SimpleDateFormat;
import java.util.Date;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

@Component
public class Scheduler {
   @Scheduled(fixedRate = 1000)
   public void fixedRateSch() {
      SimpleDateFormat sdf = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss.SSS");

      Date now = new Date();
      String strDate = sdf.format(now);
      System.out.println("Fixed Rate scheduler:: " + strDate);
   }
}

```

请观察以下屏幕截图，其中显示了在 09:12:00 启动的应用程序，此后每隔一个固定速率调度程序任务都已执行。

![执行固定速率调度程序任务](img/3db07fd2553fc73ed8d8adcda7ca6f7e.png)

## 固定延迟

固定延迟调度程序用于在特定时间执行任务。它应该等待上一个任务完成。这些值应以毫秒为单位。示例代码如下所示 -

```
@Scheduled(fixedDelay = 1000, initialDelay = 1000)
public void fixedDelaySch() {
}

```

这里，initialDelay是在初始延迟值之后任务第一次执行的时间。

下面显示了应用程序启动完成后 3 秒后每秒执行一次任务的示例 -

```
package com.tutorialspoint.demo.scheduler;

import java.text.SimpleDateFormat;
import java.util.Date;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

@Component
public class Scheduler {
   @Scheduled(fixedDelay = 1000, initialDelay = 3000)
   public void fixedDelaySch() {
      SimpleDateFormat sdf = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss.SSS");
      Date now = new Date();
      String strDate = sdf.format(now);
      System.out.println("Fixed Delay scheduler:: " + strDate);
   }
}

```

请观察以下屏幕截图，其中显示了在 09:18:39 启动的应用程序，每 3 秒后，固定延迟调度程序任务每秒执行一次。

![固定延迟调度程序任务执行](img/3a3d3ff02d86f33d8ed7201626e09a53.png)