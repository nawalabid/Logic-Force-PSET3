from collections import deque

def broadcast_network_feed(N,Q,K):
    subscriptions=[set() for i in range(N+1)]
    messages=[deque(maxlen=K) for i in range(N+1)]
    all_messages=[]

    operation_order=0

    operations = [("S", 1, 2),("S", 1, 3),("B", 2, 5),("B", 3, 9),("F", 1),("U", 1, 2),("B", 3, 6),("F", 1),("F", 2)]
    message_id=1

    for i in range(Q):
        op=operations[i]
        operation_order+=1
        if op[0]=="B":
            u =op[1]
            m =op[2]

            message={"id":message_id,"sender_unit":u,"value":m,"timestamp":operation_order,"critical": (m % 3 == 0)}
            messages[u].append(message_id)
            all_messages.append(message)
            message_id+=1

        elif op[0]=="S":
            u=op[1]
            v=op[2]
            subscriptions[u].add(v)

        elif op[0] == "U":
            u =op[1]
            v =op[2]
            if v in subscriptions[u]:
                subscriptions[u].remove(v)

        elif op[0]=="F":
            u=op[1]
            list_feed=[]
            for message in reversed(all_messages):
                if message["id"] not in messages[message["sender_unit"]]:
                    continue

                if message["sender_unit"] == u or message["sender_unit"] in subscriptions[u]:
                    list_feed.append(message)
                if len(list_feed) == 10:
                    break

            if not list_feed:
                print("EMPTY")
            else:
                ids = [str(m["id"]) for m in list_feed]
                print(" ".join(ids))

N=3
Q=9
K=2
print(f"{N} {Q} {K}")
broadcast_network_feed(N,Q,K)
