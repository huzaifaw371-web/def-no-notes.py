def no_notes(a):
    Q = [2000, 500, 200, 100, 50, 20, 10]
    X = 0
    for i in range(7):
        q = q[i]
        x = a//q
        print("notes of {} = {}".format(q, x))
        a = a%q

        amount = int(input("enter total amount"))
        no_notes(amount)