"""
Word Ladder
تحويل كلمة إلى أخرى بتغيير حرف واحد في كل خطوة، بشرط أن تكون كل كلمة وسيطة صحيحة.
BFS يعطي أقصر سلسلة (shortest ladder).

الاستخدام:
    python word_ladder.py                    # قائمة كلمات مدمجة صغيرة
    python word_ladder.py words.txt          # قائمة كلمات من ملف (كلمة في كل سطر)
"""

import sys
from collections import defaultdict, deque

# قائمة صغيرة مدمجة للتجربة
BUILTIN_WORDS = """
hit hot dot dog cog lot log hog dig dug fog fig big bag bat cat cot cut hut
cold cord card ward warm word worm corm core care dare date mate make male
mile mild wild wind wine wire fire fine line lane lone love live five
cave gave game came cake lake like bike bite site sit sat mat map cap cop top
""".split()


def load_words(path=None):
    if path:
        with open(path, encoding="utf-8") as f:
            return {w.strip().lower() for w in f if w.strip().isalpha()}
    return set(BUILTIN_WORDS)


def build_buckets(words):
    """
    نجمع الكلمات حسب "الأنماط": hot -> *ot, h*t, ho*
    أي كلمتين تشتركان في نمط واحد تختلفان بحرف واحد فقط.
    هذا أسرع بكثير من مقارنة كل كلمة بكل كلمة.
    """
    buckets = defaultdict(list)
    for w in words:
        for i in range(len(w)):
            buckets[w[:i] + "*" + w[i + 1:]].append(w)
    return buckets


def word_ladder(start, end, words):
    """يعيد أقصر سلسلة من start إلى end، أو None إن لم توجد."""
    start, end = start.lower(), end.lower()

    if len(start) != len(end):
        raise ValueError("الكلمتان يجب أن تكونا بنفس الطول.")
    words = {w for w in words if len(w) == len(start)} | {start, end}
    if end not in words:
        return None

    buckets = build_buckets(words)
    parent = {start: None}
    queue = deque([start])

    while queue:
        word = queue.popleft()
        if word == end:
            break
        for i in range(len(word)):
            pattern = word[:i] + "*" + word[i + 1:]
            for nxt in buckets[pattern]:
                if nxt not in parent:
                    parent[nxt] = word
                    queue.append(nxt)

    if end not in parent:
        return None

    # إعادة بناء المسار من النهاية إلى البداية
    path, node = [], end
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]


def show(path):
    if path is None:
        print("لا توجد سلسلة صالحة بين الكلمتين.")
        return
    print(" -> ".join(path))
    print(f"عدد الخطوات: {len(path) - 1}")


if __name__ == "__main__":
    words = load_words(sys.argv[1] if len(sys.argv) > 1 else None)
    print(f"تم تحميل {len(words)} كلمة.")
    print("اكتب كلمة البداية والنهاية (أو q للخروج).")

    while True:
        start = input("\nكلمة البداية: ").strip()
        if start.lower() == "q":
            break
        end = input("كلمة النهاية: ").strip()
        if end.lower() == "q":
            break
        try:
            show(word_ladder(start, end, words))
        except ValueError as e:
            print("خطأ:", e)
