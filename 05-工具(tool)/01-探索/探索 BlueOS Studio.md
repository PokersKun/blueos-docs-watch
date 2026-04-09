BlueOS Studio 是用于开发 BlueOS（蓝河操作系统）应用的官方集成开发环境 (IDE)。建立在 [Visual Studio Code](https://code.visualstudio.com) （以下简称 VS Code）的基础上，它继承了 VS Code 的全部功能，比如代码编辑、插件集成、主题定制及个性化设置。此外，BlueOS Studio 还引入了一系列专门针对 BlueOS 应用开发的增强功能，它们包括但不限于：

  - 智能编码补全；
 - 实时编译预览；
 - 全方位应用调试；
 - UI 自动化测试；

 本文主要介绍 BlueOS Studio 的核心功能。如需查看最新的功能更新和改进，可访问 [BlueOS Studio 版本说明](/releases)。


## 项目结构

 一个典型的 BlueOS 应用项目由配置文件 `manifest.json`、入口文件 `app.ux` 和页面代码组成。更完备的项目还需要包含各类资源文件，例如图片、样式等，并且应将公共代码抽象为组件。以下是官方推荐的项目结构：


```
└── src
│   ├── assets          # 存放公共资源，比如图像、样式、JavaScript 代码和图标字体
│   │   ├── images      # 存放公共图片资源，例如 png、jpg、svg 文件
│   │   ├── styles      # 存放公共样式资源，如 less、css、sass 文件
│   │   ├── js          # 存放通用的 JavaScript 代码
│   │   └── iconfont    # 存放图标字体文件
│   ├── helper          # 包含项目自定义的工具函数和辅助模块
│   │   ├── ajax.js     # 对系统的 fetch API 进行链式封装
│   │   └── utils       # 封装的实用工具类方法
│   ├── pages           # 存放页面级代码
│   ├── app.ux          # 应用的入口文件
│   ├── manifest.json   # 应用的基本配置信息
│   └── components      # 存放公共组件
└── package.json        # 定义项目所需模块和配置信息的文件
```


## 管理依赖

 BlueOS 应用开发基于前端技术栈，因此开发者可以利用 [npm](https://www.npmjs.com) 仓库中的各种第三方包来提高开发效率。您可以使用 `yarn` 或 `npm install` 命令在终端安装所需依赖。此外，我们推荐您使用 [pnpm](https://pnpm.io) ，它是一种更快、更节省磁盘空间的依赖管理工具。


## 构建系统

 BlueOS Studio 使用 BlueOS Toolkit 作为编译构建系统。这个工具能将您的源代码打包成 `.rpk` 格式的应用程序文件，供运行在蓝河操作系统之上的各种设备使用。BlueOS Toolkit 内嵌于 BlueOS Studio，但也可以作为本地依赖安装并通过命令行来调用，执行应用编译任务。它的关键功能包括：

  - 将 BlueOS 应用源码构建为 BlueOS 应用；
 - 自定义、配置和扩展构建流程；
 - 辅助调试 BlueOS 应用；
 - 优化 BlueOS 应用代码和资源；

 通过配置 `build.config.js` 文件，您可以自定义项目的构建流程，具体配置选项和用法请参考 [编译构建](/debug/compile) 文档。


## 调试分析

 BlueOS Studio 集成了 DevTools 模拟调试，此工具为模拟器环境设计，提供与 Chrome DevTools 相似的调试体验，旨在帮助开发者进行代码调试和性能优化。

 目前，DevTools 提供了 Elements、Network、Storage、Memory、Snapshot 等调试面板，可以帮助您实时编辑页面并快速诊断问题。后续，我们将陆续推出 Source、Component、State 等新面板，以进一步增强调试能力。如需了解更多关于 Devtools 调试的信息，请参阅[模拟器调试](/debug/devtools/)。
