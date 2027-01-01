from collections import deque
class Solution:

    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        bank = set(bank)

        queue = deque([(startGene, 0)])
        visited = set()

        def mutate(gene, bank):
            mutations = [
                'A',
                'C',
                'T',
                'G'
            ]

            valid_mutations = []
            for idx, c in enumerate(gene):
                copy_list = list(gene)

                for m in mutations:
                    if m == c:
                        continue
                    copy_list[idx] = m
                    copy = ''.join([ch for ch in copy_list])

                    if copy not in bank:
                        continue
                    valid_mutations.append(copy)

            return valid_mutations

        while queue:
            current, count = queue.popleft()

            if current == endGene:
                return count
            
            # find mutations
            mutants = mutate(current, bank)

            for mutant in mutants:
                if mutant in visited:
                    continue
                
                visited.add(mutant)
                queue.append((mutant, count + 1))


        return -1