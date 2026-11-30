# Binary Search

# Day 4 — Finding a Product in a Warehouse

### Problem 4

[solution.py](./04_basic_binary_search/problem_4_solution.py)

## 📦 Real-life scenario: Warehouse inventory lookup

You're building an inventory system for a warehouse.

The warehouse stores product IDs in ascending order:

```
product_ids = [101, 108, 115, 123, 140, 155, 170]
```

A worker needs to find a product with ID `140`.

Your program should return its index.

If the product does not exist, return `-1`.

---

## Your programming version

Implement:

```
def search_product(product_ids, target):
    ...
```

Example:

```
product_ids = [101, 108, 115, 123, 140, 155, 170]

search_product(product_ids, 140)
```

Expected:

```
4
```

Another example:

```
search_product(product_ids, 130)
```

Expected:

```
-1
```

---

## ⚠️ Important clue

The product IDs are **already sorted**.

A straightforward approach checks each product until it finds the target.

But imagine a warehouse with one million products.

You could instead check the middle product first.

```
[101, 108, 115, 123, 140, 155, 170]
                 ↑
               Middle
```

If the target is `140` and the middle value is `123`, what can you conclude?

Because the list is sorted, you can eliminate part of the search space.

---

## Think before coding

1. What would a linear search do?
2. Why is sorted order useful?
3. Where should the left pointer start?
4. Where should the right pointer start?
5. How do you calculate the middle index?
6. What should happen if the middle value equals the target?
7. What should happen if the middle value is smaller than the target?
8. What should happen if the middle value is larger than the target?
9. When should the loop stop?
10. Why is binary search `O(log n)` instead of `O(n)`?

Try to discover:

```
Left                    Right
  ↓                       ↓
[101, 108, 115, 123, 140, 155, 170]
                 ↑
               Middle

Target > Middle
      ↓
Discard left half
      ↓
Search remaining half
```

---

# Day 5 — Finding the First Available Appointment

### Problem 5

[solution.py](./05_binary_search_boundaries/problem_5_solution.py)

## 📅 Real-life scenario: Appointment scheduling

You're building an appointment system for a clinic.

The clinic records whether each time slot is available.

```
slots = [False, False, False, True, True, True]
```

Here:

- `False` means the slot is unavailable.
- `True` means the slot is available.

The slots are arranged in chronological order, and once availability becomes `True`, all later slots are also available.

Your task is to find the **index of the first available slot**.

---

## Your programming version

Implement:

```
def first_available_slot(slots):
    ...
```

Example:

```
slots = [False, False, False, True, True, True]
```

Expected:

```
3
```

Another example:

```
slots = [False, False, False, False]
```

Expected:

```
-1
```

And:

```
slots = [True, True, True]
```

Expected:

```
0
```


# Day 6 — Minimum Delivery Capacity

### Problem 6

[solution.py](./06_binary_search_on_answer/problem_6_solution.py)

## 🚚 Real-life scenario: Delivery truck capacity

You're managing a delivery company.

Packages must be delivered within a specified number of days. Each package has a weight, and packages must be loaded in their original order.

For example:

```
weights = [3, 2, 2, 4, 1, 4]
days = 3
```

The truck has a maximum weight capacity.

If the next package would exceed that capacity, it must be delivered on the next day.

Your task is to find the **minimum truck capacity** that allows all packages to be delivered within the given number of days.

---

## Your programming version

Implement:

```
def min_capacity(weights, days):
    ...
```

Example:

```
weights = [3, 2, 2, 4, 1, 4]
days = 3
```

Expected:

```
6
```

One possible arrangement with capacity `6` is:

```
Day 1: [3, 2]       Total = 5
Day 2: [2, 4]       Total = 6
Day 3: [1, 4]       Total = 5
```

A capacity of `5` cannot complete the deliveries in only three days.

---

## ⚠️ Important clue

You don't know the answer in advance, but you can test a possible capacity.

For example:

```
Capacity = 4
Capacity = 6
Capacity = 10
```

For each capacity, determine how many days are required.

Notice the pattern:

- If a capacity works, any larger capacity also works.
- If a capacity fails, any smaller capacity also fails.

This creates a **monotonic condition**, which is a powerful signal for binary search on the answer.

---

## Think before coding

1. What is the smallest possible capacity?
2. What is the largest capacity you would ever need?
3. How would you calculate the number of days needed for a given capacity?
4. What happens when adding the next package exceeds the capacity?
5. How can you decide whether a capacity is valid?
6. If a capacity is valid, should you search for a larger or smaller one?
7. If a capacity is invalid, which direction should you search?
8. How can you avoid checking every possible capacity?
9. Why does the monotonic property make binary search possible?
10. What is the overall time complexity?

Try to discover:

```
Possible capacities
        ↓
Test middle capacity
        ↓
Can all packages be delivered in time?
        ↓
    Yes       No
     ↓         ↓
Try smaller  Try larger
capacity     capacity
        ↓
Find the minimum valid capacity
```

---

# Day 7 — Mixed Problem: Smart Warehouse Monitoring

### Problem 7

[solution.py](./07_mixed_pattern_recognition/problem_7_solution.py)

## 🏭 Real-life scenario: Warehouse temperature monitoring

You're building a monitoring system for a warehouse.

A sensor records the temperature every minute:

```
temperatures = [30, 32, 31, 35, 34, 36, 33]
```

The monitoring system needs to answer two questions:

1. For each minute, how many minutes must pass until the temperature is higher than the current reading?
2. What is the earliest minute when the temperature reaches or exceeds a target temperature?

For example, the target temperature is:

```
target = 34
```

The first temperature that reaches or exceeds `34` is at index `3`, where the reading is `35`.

However, there is a catch: **the temperature readings are not sorted**, so you cannot directly apply binary search to the original list.

Your job is to implement both operations correctly.

---

## Your programming version

Implement:

```
def next_warmer_period(temperatures):
    ...

def first_temperature_at_least(temperatures, target):
    ...
```

Example:

```
temperatures = [30, 32, 31, 35, 34, 36, 33]

next_warmer_period(temperatures)
```

Expected:

```
[1, 2, 1, 2, 1, 0, 0]
```

For the second function:

```
first_temperature_at_least(temperatures, 34)
```

Expected:

```
3
```

Return `-1` if no temperature reaches the target.

---

## ⚠️ Important clue

These two tasks look similar because both analyze temperatures, but their underlying patterns are different.

- The first task asks you to find the next greater value for every position.
- The second task asks you to find the first qualifying position in the original sequence.

The first is suitable for a **monotonic stack**.

The second cannot use ordinary binary search on the original unsorted list. You must reason about how to find the earliest qualifying position without assuming sorted order.

---
