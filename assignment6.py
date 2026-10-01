import numpy as np
def take_input(n):
    objects = []
    for i in range(n):
        object = []
        value = int(input(f"Enter the value of object no. {i+1} : "))
        object.append(value)
        weight = int(input(f"Enter the weight of object no. {i+1} : "))
        object.append(weight)
        objects.append(object)
    return objects



def knapsack_bottom_up(n, capacity, objects, table):
    #base conditions
    
    for m in range(1, n+1):
        for w in range(1, capacity + 1):
            
            #Debugging
            #print(f"For available weight = {w}, Object no. = {m}, Properties(Value, Weight) = {objects[m-1]}")
            #print("objects[m-1][1] <= w:", (objects[m-1][1] <= w))
            #check if it fits
            if objects[m-1][1] <= w:
                
                
                take = table[m-1][w - objects[m-1][1]] + objects[m-1][0]
                dont_take = table[m-1][w]
                #print(f"take = {take}, dont_take = {dont_take}")
                table[m][w] = max(take, dont_take)
            
            else:
                table[m][w] =  table[m-1][w]
            
    print(table)
    print("Maximum value : ", table[n][capacity])
    
    
n = int(input("How many different types of objects you have? (Enter Whole No.) : "))
capacity = int(input("Weight Capacity of the bag : "))

objects = take_input(n)
table = np.full((n+1, capacity + 1), 0)
#print(objects)
knapsack_bottom_up(n, capacity, objects, table)


def knapsack_top_down(n, capacity, objects, table):
    
    if n==0 or capacity ==0:
        return 0
    
    weight, value = objects[n-1][1], objects[n-1][0]
    
    if table[n][capacity] == -1:
        
        if weight<=capacity:
            take = knapsack_top_down(n-1, capacity-weight, objects, table) + value
            dont_take = knapsack_top_down(n-1, capacity, objects, table)
            table[n][capacity] = max(take, dont_take)
        else:
            table[n][capacity] = knapsack_top_down(n-1, capacity, objects, table)
    
    return table[n][capacity]
            
    
n = int(input("How many different types of objects you have? (Enter Whole No.) : "))
capacity = int(input("Weight Capacity of the bag : "))
table = np.full((n+1, capacity + 1), -1)
objects = take_input(n)
print("Maximum Value : ", knapsack_top_down(n, capacity, objects, table))