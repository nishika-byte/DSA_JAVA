class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        left = 0
        max_length = 0
        freq = {}

        for right in range(len(fruits)):
            fruit = fruits[right]
            freq[fruit] = freq.get(fruit, 0) + 1

            while len(freq) > 2:
                left_fruit = fruits[left]
                freq[left_fruit] -= 1

                if freq[left_fruit] == 0:
                    del freq[left_fruit]

                left += 1

            max_length = max(max_length, right - left + 1)

        return max_length
