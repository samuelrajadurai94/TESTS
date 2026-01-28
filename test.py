import request

numbers =[1,2,4,5,7,8,10]

def missing_num(num):
    ans = []
    for i in range(1,10):
        if i not in num:
            ans.append(i)
    return ans


print(missing_num(numbers))

data1 = missing_num(numbers)

api_url ='www.samuel.com'

request.post(api_url,tokens, json = data1)
        