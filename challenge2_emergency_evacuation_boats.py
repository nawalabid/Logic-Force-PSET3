def emergency_evacuation_boats(N,Q,limit):
    w= [30, 50, 60, 40, 70, 80]
    sorted_w=sorted(w)
    priority = [1, 0, 1, 0, 0, 1]
    minimum_boats=0
    L=0
    R=N-1

    while L <= R:
       if sorted_w[L]+sorted_w[R]<=limit:
           minimum_boats+=1
           L+=1
           R-=1
       else:
           minimum_boats+=1
           R-=1

    print("Minimum boats:",minimum_boats)

    for q in range(Q):
        if q==Q-1:
            query="REMAINING"
            B=2
        else:
            query="CANPAIR"
            X=q%N
            Y=(q+1)%N

        if query=="CANPAIR":
            if w[X] + w[Y]<= limit and not (priority[X] == 1 and priority[Y] == 1):
                print("Yes")
            else:
                print("No")
        elif query=="REMAINING":
            boats = 0
            people_evacuated=0
            remaining=list(range(N))
            remaining.sort(key=lambda i: w[i])

            L = 0
            R = N - 1

            while L <= R and boats<B:
                if priority[remaining[R]] == 1:
                    people_evacuated += 1
                    R -= 1

                elif w[remaining[L]] + w[remaining[R]] <= limit and L != R and priority[remaining[L]] == 0:
                    people_evacuated += 2
                    L += 1
                    R -= 1
                else:
                    people_evacuated += 1
                    R -= 1
                boats+=1

            people_not_evacuated=N-people_evacuated
            print(f"Remaining {B}: {people_not_evacuated} people can not be evacuated")

N=6
print("Number of people:",N)
Q=3
print("Number of queries:",Q)
limit=100
print("Limit (maximum total weight per boat):",limit)
emergency_evacuation_boats(N,Q,limit)