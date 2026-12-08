import requests

data_to_be_sent = {
    'number1':'2.5',
    'number2':'2',
    'process':'division'
}

url='http://127.0.0.1:5000/operation'
response=requests.post(url=url,data=data_to_be_sent)

if response.status_code == 200:
    print(response.text)
else:
    print(f"error code: {response.status_code}")