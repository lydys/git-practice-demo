# 导入请求库
import requests

def get_github_user_info(username: str):
    url = f"https://api.github.com/users/{username}"
    resp = requests.get(url)
    # 接口请求状态判断
    if resp.status_code != 200:
        print("请求失败，检查用户名！")
        return None
    # 转json
    data = resp.json()
    # 提取我们想要的字段
    result = {
        "login用户名": data["login"],
        "bio简介": data["bio"],
        "public_repos公开仓库数": data["public_repos"],
        "followers粉丝数量": data["followers"]
    }
    return result

if __name__ == "__main__":
    # 这里是用户名，不是密钥！可以放这里，不属于secret token
    user_name = "lydys"
    info = get_github_user_info(user_name)
    if info:
        print("==== GitHub用户信息 ====")
        for k, v in info.items():
            print(f"{k}：{v}")
