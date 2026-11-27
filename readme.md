# DSA

## BIG O NOTATION

    Big  O notation is a way to measure the efficency of an algorithm, it doesn't measure time in seconds (because computer vary),  but rather "How the number of steps grows as the input data grows ".
    it focus on the worst- case scenero if i give this code a massive amount of data, will it crash, or will it handle it smothly 

## THe 4 main types of BIG O

1. O(1) constant Time (the best)
    O(1) The code takes the exact same number of steps, no matter how big the data is.
    How to spot it: No loops, just a direct action or lookup
    Example: Grabbinh 'my_list[0]. whether the list has 10 items or 10 million, it takes one step

2. O(log n) Logarithm Time ( the fast searcher)
    The numbet of steps grows very slowly because the remaning work is cut in half every step.
    How to spot it: The data is sorted, and you divide and conquer (e.g binary  search)
    Example: Searchin a 1,000 page dictionary, you open to the middle, decide which half the word is in, and throw the other half away

3. O(n) Linear time (The standard loop)
    The number of steps grows exactly in proportion to the data
    How to spot it: You have one single loops going through the data
    Example: A single for loop, if the the list has 1,000 items

4. O(n^2) Quadratic time (THe dange zone)
    The numeber of steps grows exponetially, adding a little data makes the time explode
    How to spot it: A nested loop (a loop inside another loop)
    Example: comparing every item to every other item. 10 items = 100 steps 1,000 items = 1,000,000 steps 

## ARRAY 
    An array is a continous block of memory that stores items of the same type

    KEY FEATURES 
    1. Indexing starts at [0] (first item is my_list[0])
    2. Big O of access: 0(1) (becaue you can jump straight to an index)
    3. Big O of search: O(n)  because you have to look at everyitme one by one to find what you want 
    4. Big O of append: O(1) it just puts it at the end