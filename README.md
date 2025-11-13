记账系统

概述

记账系统是一个全面的应用程序，旨在帮助用户管理财务交易、跟踪债务并生成报告。它提供了一个用户友好的界面，用于记录收入和支出、管理标签和模板，并生成有洞察力的报告。

功能特性

• 用户注册与身份验证

• 财务交易管理（创建、更新、删除、搜索）

• 用于分类交易的标签管理

• 用于快速录入重复交易的模板管理

• 债务管理，包括利息计算和逾期检查

• 报告生成（日报、月报、年报），支持导出至 Excel

项目结构

├── src
│   ├── main.py                     # 应用程序入口点
│   ├── models                       # 数据模型目录
│   │   ├── user.py                 # 用户模型
│   │   ├── transaction.py           # 交易记录模型
│   │   ├── tag.py                   # 标签模型
│   │   ├── template.py              # 模板模型
│   │   ├── debt.py                  # 债务模型
│   │   └── report.py                # 报告模型
│   ├── services                     # 业务逻辑目录
│   │   ├── auth_service.py          # 身份验证服务
│   │   ├── transaction_service.py    # 交易记录服务
│   │   ├── template_service.py       # 模板服务
│   │   ├── debt_service.py           # 债务服务
│   │   └── report_service.py         # 报告服务
│   ├── controllers                  # 请求处理控制器目录
│   │   ├── transaction_controller.py  # 交易记录控制器
│   │   ├── report_controller.py       # 报告控制器
│   │   ├── template_controller.py     # 模板控制器
│   │   └── debt_controller.py         # 债务控制器
│   ├── db                           # 数据库管理目录
│   │   ├── database.py               # 数据库连接与设置
│   │   └── repositories.py           # CRUD 操作仓库类
│   └── utils                        # 工具函数目录
│       ├── validators.py             # 输入验证函数
│       └── serializers.py            # 数据序列化函数
├── tests                            # 单元测试目录
│   ├── test_models.py               # 模型测试
│   ├── test_services.py             # 服务测试
│   └── test_controllers.py          # 控制器测试
├── requirements.txt                 # 项目依赖
├── setup.py                         # 打包信息
└── README.md                        # 项目文档


安装步骤

1. 克隆代码库：

   git clone <代码库-url>
   cd bookkeeping_system
   

2. 安装所需依赖：

   pip install -r requirements.txt
   

3. 运行应用程序：

   python src/main.py
   

使用方法

• 启动应用程序后，用户可以注册或登录。

• 用户可以管理其交易记录，使用标签进行分类，并利用模板快速录入。

• 系统允许用户跟踪债务，并生成各种报告以更好地进行财务管理。

贡献指南

欢迎贡献代码！如有任何功能增强或错误修复，请提交拉取请求或创建问题。

许可证

本项目基于 MIT 许可证。详见 LICENSE 文件。