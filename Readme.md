项目结构（简易版）

nihouApiTest/
├── data/ # 存放YAML测试数据
│ └── test_demo.yaml
├── testCase/ # 存放测试用例
│ └── test_demo.py
└── pytest.ini # （可选）pytest配置文件
└── requirements.txt # 新增依赖管理文件

# 项目启动顺序如下：

# 1. 创建虚拟环境

`python -m venv venv`

# 2. 激活（Windows）

`venv\Scripts\activate`

# 3. 激活（Mac/Linux）

`source venv/bin/activate`

# 4. 安装依赖

`pip install -r requirements.txt`

# 5. 运行测试并生成Allure结果

`pytest testCase/ --alluredir=./allure-results`

# 6. 生成并打开报告

`allure generate ./allure-results -o ./allure-report --clean`
`allure open ./allure-report`

# 一次性安装所有的库(推荐方法二)

方法一：`pip install pytest allure-pytest pyyaml requests`
方法二：
`requirements.txt` 配置（pytest allure-pytest pyyaml requests）
`pip install -r requirements.txt` # 安装
