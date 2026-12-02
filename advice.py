# 导入requests库，用来发送网络请求、调用API
import requests

# 定义API接口地址（随机名言公开接口）
url = "https://api.adviceslip.com/advice"

# 向接口发送GET请求，设置超时时间10秒，防止一直卡住
resp = requests.get(url,timeout=10)

# 自动判断请求是否出错，如果是404、500等错误，直接抛出异常
resp.raise_for_status()

# 把接口返回的JSON文本，转换成Python字典，方便取值
res =  resp.json()

# 从字典里面取出嵌套字段slip下的advice，也就是建议文本
advice_text = res["slip"]["advice"]

# 在控制台打印拿到的随机建议
print("随机建议：",advice_text)

# 判断建议字符串长度是否大于20个字符
if len(advice_text)>20:
    # 满足大于20字符，打印长提示
    print("✅ 这条建议文字很长")
else:
    # 不满足，打印短提示
    print("✅ 这条建议很短")
