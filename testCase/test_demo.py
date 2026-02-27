import pytest
import requests
import yaml
import allure

# 读取YAML文件的函数
def load_test_data():
    with open("data/test_demo.yaml", 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    # 将YAML中的用例数据转为列表形式，供参数化使用
    # 这里只取一个用例，所以直接返回包含该用例数据的列表
    return [data["test_get"]]

@allure.feature("示例模块")
class TestDemo:
    @allure.story("GET请求测试")
    @pytest.mark.parametrize("case", load_test_data())
    def test_get_request(self, case):
        with allure.step("发送请求"):
            method = case["method"].lower()
            url = case["url"]
            params = case.get("params", {})
            response = requests.request(method, url, params=params)

        with allure.step("断言状态码"):
            assert response.status_code == case["expected_status"]

        with allure.step("断言响应中包含预期字段"):
            json_data = response.json()
            assert case["expected_key"] in json_data["args"]   # httpbin.org/get会将参数放在args中