class sum_tuple:
    #main method
    def main(self,nums,target):
        #empty dict
        lookup={}
        #iterate through the tuple
        for i,num in enumerate(nums):
            if target-num in lookup: #target number-number in the tuple
                return (lookup[target-num],i)
            #add the sum into the dict
            lookup[num]=i
#take the user input
value=int(input("Enter the sum and I will try to find the sum in the tuple"))
print("index1=%d,index2=%d"% sum_tuple().main((10,20,30,40,50,60,70),value))
      
            