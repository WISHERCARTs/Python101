def check_even(n, i):
    print('deug check..')
    return (n // (10 ** i)) % 10  % 2 == 0 

def count_number(n):
    print('debug count')
    return len(str(n))

def check_evenall(n):
    print(n)
    cc = count_number(n)
    l = []
    for i in range(cc):
        if check_even(n,i):
            l.append(i)
    return l
n = int(input('กรอกเลข'))

if n>=0:
    pp = check_evenall(n)
else:
    pp = check_evenall()
    
print('อะไรสักอย่างจำไม่ได้', pp)    