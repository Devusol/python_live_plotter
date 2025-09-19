from collections import deque 

test_queue = deque([None]*5,maxlen=5) 

for i in range(100):
    print(i)
    test_queue.append(i)
    print(list(test_queue))