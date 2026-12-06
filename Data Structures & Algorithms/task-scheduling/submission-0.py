class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        import heapq
        from collections import Counter, deque
        count_dict = Counter(tasks)
        #Creating a max-heap; with items as tuple (freq, char)
        l1 = []
        heapq.heapify(l1)
        for key, value in count_dict.items():
            heapq.heappush(l1, tuple([-1* value, key])) #-1 because max-heap
        #end for
        curr_time = 0
        task_items = deque() #To hold the tasks which need to be processed later

        while task_items or l1: #If we have tasks within the heap or the queue to process
            curr_time+=1
            if l1: #We have some tasks in the heap to process
                #Pop the elem with largest freq
                value, key = heapq.heappop(l1)
                value = -1*value #Inverting becoz of max-heap
                #print(f'Processing: {key} with value: {value}, curr_time: {curr_time}')
                value = value-1 #Decrement the freq indicating the task is processed
                if value>0:
                    #If 0 it means we have processed the task completely else add it to the queue to be processed again
                    task_items.append(tuple([value, key, curr_time+n]))
            #print(f'curr_time: {curr_time}')
            #Check if is time to push the task to the heap again
            if task_items and curr_time == task_items[0][2]: #Sleep time elapsed, we can process the task again
                value, key, next_time = task_items.popleft()
                #print(f'Time to process the queue items: {key} with freq: {value}, next_time: {next_time}')
                heapq.heappush(l1, tuple([-1*value, key]))
        #end while
        return curr_time