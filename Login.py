import os, random, requests

with open("UA.txt", "r") as f:
    lines = f.readlines()
    UA = lines[0].strip()

HEADER_GET = {
    'X-Unity-Version': '2018.4.7f1',
    'GCA': 'X',
    'Content-Type': 'application/x-www-form-urlencoded',
    'CDNDataVersion': '6423',
    'User-Agent': UA,
    'Response-Crypt': 'enable',
    'Host': 'elb.housamo.jp',
    'Connection': 'Keep-Alive',
    'Accept-Encoding': 'gzip',
}

HEADER_POST = {
    'Expect': '100-continue',
    'X-Unity-Version': '2018.4.7f1',
    'GCA': 'X',
    'Content-Type': 'application/x-www-form-urlencoded',
    'CDNDataVersion': '6423',
    'User-Agent': UA,
    'Response-Crypt': 'enable',
    'Host': 'elb.housamo.jp',
    'Connection': 'Keep-Alive',
    'Accept-Encoding': 'gzip'
}

#获取最新版本的HousamoAPI更新User-Agent
res0 = requests.get('https://elb.housamo.jp/gateway/list', headers=HEADER_GET)
UA = 'HousamoAPI/' + res0.headers['ClientVersion'] + ' Android OS 16.0 / API-36 (OnePlus/PJF110/OP5CFBL1:16/UKQ1.231108.001/U.2f3586c-dab26b-dbd0c4:user/release-keys)'
with open("UA.txt", "w") as f:
    f.write(f"{UA}\n")
    f.write(f"{random.random()}\n")    #防止官方长期不更新API仓库不活跃

#登录
def login_by_authkey(auth_key):
    data = {'auth_key': auth_key}

    url1 = 'https://elb.housamo.jp/account/login'
    url2 = f'https://elb.housamo.jp/user/status?auth_key={auth_key}'
    url3 = f'https://elb.housamo.jp/mypage/status?auth_key={auth_key}'

    res1 = requests.post(url1, headers = HEADER_POST, data = data)
    res2 = requests.get(url2, headers = HEADER_GET)
    res3 = requests.get(url3, headers = HEADER_GET)

    print("login:", res1.status_code)
    print("user status:", res2.status_code)
    print("mypage status:", res3.status_code)

if __name__ == '__main__':
    for name, auth_key in os.environ.items():
        if name.startswith('AUTH_KEY_') and auth_key:
            login_by_authkey(auth_key)
