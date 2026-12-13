class Solution:
    def ladderLength(self, st: str, ed: str, wordList: list[str]) -> int:
        wordList.append(st)
        allwords=list(wordList)
        wordList=set(wordList)
        if ed not in wordList:
            return 0

        adj=defaultdict(list)
        for words in allwords:
            for i in range(len(words)):
                for c in "qwertyuiopasdfghjklzxcvbnm":
                    if words[i]==c:continue
                    nextWord=words[:i]+c+words[i+1:]

                    if nextWord in wordList:
                        adj[words].append(nextWord)
        visited=set()
        queue=deque()
        visited.add(st)
        queue.append(st)
        level=0
        while queue:
            level+=1
            for _ in range(len(queue)):
                node=queue.popleft()
                if node==ed:
                    return level
                for neigh in adj[node]:
                    if neigh not in visited:
                        visited.add(node)
                        queue.append(neigh)
        return 0