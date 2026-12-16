# DSA: 50 Essential Interview Problems

Fifty standalone Python 3 solutions, one file per question. Every file contains the main algorithm, a short approach/complexity note, and a runnable assertion-based example. No third-party dependencies (Python 3.9+).

## Run

```bash
python solutions/001_two_sum.py
python scripts/run_all.py
```

The GitHub Actions workflow also runs all embedded examples on every push and pull request to `main`.

## Complete problem index

001. [Two Sum](solutions/001_two_sum.py)
002. [Best Time to Buy and Sell Stock](solutions/002_best_time_to_buy_sell_stock.py)
003. [Contains Duplicate](solutions/003_contains_duplicate.py)
004. [Product of Array Except Self](solutions/004_product_except_self.py)
005. [Maximum Subarray](solutions/005_maximum_subarray.py)
006. [Maximum Product Subarray](solutions/006_maximum_product_subarray.py)
007. [3Sum](solutions/007_three_sum.py)
008. [Container With Most Water](solutions/008_container_with_most_water.py)
009. [Trapping Rain Water](solutions/009_trapping_rain_water.py)
010. [Valid Anagram](solutions/010_valid_anagram.py)
011. [Group Anagrams](solutions/011_group_anagrams.py)
012. [Top K Frequent Elements](solutions/012_top_k_frequent_elements.py)
013. [Longest Consecutive Sequence](solutions/013_longest_consecutive_sequence.py)
014. [Valid Palindrome](solutions/014_valid_palindrome.py)
015. [Longest Substring Without Repeating Characters](solutions/015_longest_substring_without_repeating.py)
016. [Longest Repeating Character Replacement](solutions/016_longest_repeating_character_replacement.py)
017. [Minimum Window Substring](solutions/017_minimum_window_substring.py)
018. [Valid Parentheses](solutions/018_valid_parentheses.py)
019. [Min Stack](solutions/019_min_stack.py)
020. [Daily Temperatures](solutions/020_daily_temperatures.py)
021. [Binary Search](solutions/021_binary_search.py)
022. [Search in Rotated Sorted Array](solutions/022_search_rotated_sorted_array.py)
023. [Find Minimum in Rotated Sorted Array](solutions/023_find_minimum_rotated_array.py)
024. [Reverse Linked List](solutions/024_reverse_linked_list.py)
025. [Merge Two Sorted Lists](solutions/025_merge_two_sorted_lists.py)
026. [Linked List Cycle](solutions/026_linked_list_cycle.py)
027. [Remove Nth Node From End](solutions/027_remove_nth_node_from_end.py)
028. [Maximum Depth of Binary Tree](solutions/028_maximum_depth_binary_tree.py)
029. [Same Tree](solutions/029_same_tree.py)
030. [Invert Binary Tree](solutions/030_invert_binary_tree.py)
031. [Binary Tree Level Order Traversal](solutions/031_binary_tree_level_order.py)
032. [Validate Binary Search Tree](solutions/032_validate_binary_search_tree.py)
033. [Kth Smallest Element in a BST](solutions/033_kth_smallest_bst.py)
034. [Number of Islands](solutions/034_number_of_islands.py)
035. [Clone Graph](solutions/035_clone_graph.py)
036. [Course Schedule](solutions/036_course_schedule.py)
037. [Pacific Atlantic Water Flow](solutions/037_pacific_atlantic_water_flow.py)
038. [Rotting Oranges](solutions/038_rotting_oranges.py)
039. [Climbing Stairs](solutions/039_climbing_stairs.py)
040. [Coin Change](solutions/040_coin_change.py)
041. [Longest Increasing Subsequence](solutions/041_longest_increasing_subsequence.py)
042. [Word Break](solutions/042_word_break.py)
043. [House Robber](solutions/043_house_robber.py)
044. [Unique Paths](solutions/044_unique_paths.py)
045. [Combination Sum](solutions/045_combination_sum.py)
046. [Subsets](solutions/046_subsets.py)
047. [Permutations](solutions/047_permutations.py)
048. [Merge Intervals](solutions/048_merge_intervals.py)
049. [Jump Game](solutions/049_jump_game.py)
050. [LRU Cache](solutions/050_lru_cache.py)

## Topics and interview patterns

- Arrays and hashing: 001–006, 010–013
- Two pointers: 007–009, 014
- Sliding window: 015–017
- Stack / monotonic stack: 018–020
- Binary search: 021–023
- Linked lists: 024–027
- Trees and BSTs: 028–033
- Graphs: 034–038
- Dynamic programming: 039–044
- Backtracking: 045–047
- Intervals and greedy: 048–049
- Data structure design: 050

## Recommended practice loop

1. Attempt each question without looking at the implementation.
2. Identify the pattern and state the invariant.
3. Explain time and space complexity.
4. Run the file and test edge cases (empty input, duplicates, negative values, and boundaries).
5. Revisit difficult problems after 1, 3, 7, and 14 days.

Solutions follow common LeetCode-style method signatures. Linked-list and tree node classes are included where needed, so examples run independently. Some graph/grid problems intentionally mutate their input, as is conventional for in-place flood fill.
