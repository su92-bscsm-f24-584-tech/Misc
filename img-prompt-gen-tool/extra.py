class Similarity:

    @staticmethod
    def jaro_similarity(s1, s2):
        if s1 == s2:
            return 1.0
        len1, len2 = len(s1), len(s2)
        if len1 == 0 or len2 == 0:
            return 0.0

        match_distance = max(len1, len2) // 2 - 1
        s1_matches = [False] * len1
        s2_matches = [False] * len2

        matches = 0
        transpositions = 0

        for i in range(len1):
            start = max(0, i - match_distance)
            end = min(i + match_distance + 1, len2)
            for j in range(start, end):
                if s2_matches[j]: continue
                if s1[i] == s2[j]:
                    s1_matches[i] = True
                    s2_matches[j] = True
                    matches += 1
                    break

        if matches == 0:
            return 0.0

        k = 0
        for i in range(len1):
            if not s1_matches[i]: continue
            while k < len2 and not s2_matches[k]:
                k += 1
            if k == len2:
                break
            if s1[i] != s2[k]:
                transpositions += 1
            k += 1

        transpositions //= 2

        return ((matches / len1) + (matches / len2) + ((matches - transpositions) / matches)) / 3.0

    @staticmethod
    def jaro_winkler(s1, s2, prefix_scale=0.1):
        jw = Similarity.jaro_similarity(s1, s2)
        prefix = 0
        for i in range(min(4, len(s1), len(s2))):
            if s1[i] == s2[i]: prefix += 1
            else: break
        return jw + prefix * prefix_scale * (1 - jw)

    @staticmethod
    def distance(a, b):
        # Levenshtein + JW blend
        if a == b: return 0
        if not a: return len(b)
        if not b: return len(a)

        dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]

        for i in range(len(a) + 1): dp[i][0] = i
        for j in range(len(b) + 1): dp[0][j] = j

        for i in range(1, len(a) + 1):
            for j in range(1, len(b) + 1):
                cost = 0 if a[i - 1] == b[j - 1] else 1
                dp[i][j] = min(dp[i-1][j] + 1,
                               dp[i][j-1] + 1,
                               dp[i-1][j-1] + cost)
        lev = dp[len(a)][len(b)]
        jw = Similarity.jaro_winkler(a, b)
        return lev * max(0, (1 - 0.4 * jw))  # prevents negative distance
