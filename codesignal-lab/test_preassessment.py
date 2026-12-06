from preassessment import first_unique, pair_sum, longest_unique, top_k_words, search_insert

def check(name, got, want):
    ok = got == want
    print(f"{'PASS' if ok else 'FAIL'} {name}: got {got!r} want {want!r}")
    return ok

score = 0; total = 0
for name, got, want in [
    ("P1a", first_unique("leetcode"), "l"),
    ("P1b", first_unique("aabb"), ""),
    ("P1c", first_unique("loveleetcode"), "v"),
    ("P2a", pair_sum([2, 7, 11, 15], 9), [0, 1]),
    ("P2b", pair_sum([1, 2, 3], 7), []),
    ("P2c", pair_sum([-3, 0, 3, 5], 2), [0, 3]),
    ("P3a", longest_unique("abcabcbb"), 3),
    ("P3b", longest_unique("bbbbb"), 1),
    ("P3c", longest_unique("pwwkew"), 3),
    ("P3d", longest_unique(""), 0),
    ("P4a", top_k_words(["i", "love", "leetcode", "i", "love", "coding"], 2), ["i", "love"]),
    ("P4b", top_k_words(["b", "a", "b", "a", "c"], 2), ["a", "b"]),
    ("P5a", search_insert([1, 3, 5, 6], 5), 2),
    ("P5b", search_insert([1, 3, 5, 6], 2), 1),
    ("P5c", search_insert([1, 3, 5, 6], 7), 4),
    ("P5d", search_insert([1, 3, 5, 6], 0), 0),
]:
    total += 1; score += check(name, got, want)
print(f"\nScore: {score}/{total}")
