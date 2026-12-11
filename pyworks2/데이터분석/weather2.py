
import requests
import pandas as pd
from urllib.parse import unquote

url = "https://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getUltraSrtFcst"
params = {
    "serviceKey": unquote("Kfh07Rkb5WAsh0TZ1baGNkuP6C3l78vhmJEz7uV9sZiUPOfVZ0sNo84Ay2m0kK1NTBrR4PC8IccsXZg%2B1v5OhQ%3D%3D"),
    "pageNo": "1",
    "numOfRows": "10",
    "dataType": "JSON",
    "base_date": "20261212",
    "base_time": "0500",
    "nx": "60",   # 예보지점 X 좌표
    "ny": "127"   # 예보지점 Y 좌표
}

res = requests.get(url, params=params)
data = res.json()
print(data)