class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr) - 1):
            greatest = arr[i + 1]
            j = i + 1
            while j < len(arr):
                greatest = max(greatest, arr[j])
                j+=1
            arr[i] = greatest
        arr[len(arr) - 1] = -1

        return arr

