import requests
import json

# 测试用户注册API
def test_register_api():
    # 测试URL
    url = 'http://localhost:8000/api/register/'
    
    # 测试数据1：有效的注册信息
    test_user1 = {
        'username': 'testuser1',
        'password': 'testpassword123',
        'email': 'testuser1@example.com'
    }
    
    # 测试数据2：缺少必要字段
    test_user2 = {
        'username': '',
        'password': ''
    }
    
    # 测试数据3：用户名太短
    test_user3 = {
        'username': 'ab',
        'password': 'password123'
    }
    
    # 测试数据4：密码太短
    test_user4 = {
        'username': 'testuser4',
        'password': 'abc'
    }
    
    print("===== 测试用户注册API =====")
    
    # 测试1：有效注册
    print("\n1. 测试有效注册信息：")
    response = requests.post(url, json=test_user1)
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")
    
    # 测试2：缺少必要字段
    print("\n2. 测试缺少必要字段：")
    response = requests.post(url, json=test_user2)
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")
    
    # 测试3：用户名太短
    print("\n3. 测试用户名太短：")
    response = requests.post(url, json=test_user3)
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")
    
    # 测试4：密码太短
    print("\n4. 测试密码太短：")
    response = requests.post(url, json=test_user4)
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")
    
    # 测试5：重复用户名（再次尝试注册第一个用户）
    print("\n5. 测试重复用户名：")
    response = requests.post(url, json=test_user1)
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.json()}")

if __name__ == "__main__":
    print("注意：请确保Django服务器正在运行（http://localhost:8000）")
    try:
        test_register_api()
    except requests.exceptions.ConnectionError:
        print("错误：无法连接到服务器，请确保Django服务器正在运行")
    except Exception as e:
        print(f"发生错误：{str(e)}")