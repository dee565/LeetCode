class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        score_index = {}
        for i in range(len(score)):
            score_index[score[i]] = i

        sorted_scores = sorted(score, reverse=True)
        result = [""] * len(score)

        for rank, value in enumerate(sorted_scores):
            original_index = score_index[value]

            if rank == 0:
                result[original_index] = "Gold Medal"
            elif rank == 1:
                result[original_index] = "Silver Medal"
            elif rank == 2:
                result[original_index] = "Bronze Medal"
            else:
                result[original_index] = str(rank + 1)

        return result