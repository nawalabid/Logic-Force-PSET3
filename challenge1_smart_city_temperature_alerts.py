def smart_city_temperature_alerts(N,K,Q):
    temp=[73,74,75,71,69,72,76,73]
    print(temp)

    next_warm = [0] * N
    stack_warm=[]

    for i in range(N-1,-1,-1):
        min_temp= temp[i] + K
        while stack_warm and temp[stack_warm[-1]] < min_temp:
            stack_warm.pop()
        if stack_warm:
            next_warm[i] = stack_warm[-1]
        else:
            next_warm[i]=0
        stack_warm.append(i)

    next_cold = [0] * N
    stack_cold = []

    for i in range(N -1,-1,-1):
        max_temp = temp[i] - K
        while stack_cold and temp[stack_cold[-1]] > max_temp:
            stack_cold.pop()
        if stack_cold:
            next_cold[i] = stack_cold[-1]
        else:
            next_cold[i]=0
        stack_cold.append(i)

    alert = [0] * N
    for i in range(N):
        a, b = next_warm[i], next_cold[i]
        if a == 0 and b == 0:
            alert[i] = 0
        elif a == 0:
            alert[i] = b
        elif b == 0:
            alert[i] = a
        else:
            alert[i] = min(a, b)

    is_alert_present=[]
    for x in alert:
        if x!=0:
            is_alert_present.append(1)
        else:
            is_alert_present.append(0)

    prefix = [0] * N
    prefix[0] = is_alert_present[0]
    for i in range(1, N):
        prefix[i] = prefix[i - 1] + is_alert_present[i]

    queries = [("NEXT", 3),("COUNT", 0, 7)]

    for q in queries:
        if q[0] == "NEXT":
            X =q[1]

            if alert[X] != 0 :
                print(alert[X])
            else:
                print("No Alert")
        elif q[0] == "COUNT":
            L, R =q[1],q[2]
            if L == 0:
                print(prefix[R])
            else:
                print(prefix[R] - prefix[L - 1])

N=8
K=3
Q=2
print(f"{N} {K} {Q}")
smart_city_temperature_alerts(N,K,Q)



