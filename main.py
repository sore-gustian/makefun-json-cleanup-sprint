"""First Wins, Sorted.

Writes the Node.js 22 program that is the entry: it reads a JSON
array from stdin, keeps the first record per id, sorts survivors
by ascending numeric id, and writes only the resulting array.
"""

import os

CODE = """// First record per id wins; comparison sort keeps safe-integer
// ids (negatives included) exact, where subtraction could blur.
const parts = [];
process.stdin.on("data", (chunk) => parts.push(chunk));
process.stdin.on("end", () => {
  const records = JSON.parse(Buffer.concat(parts).toString("utf8"));
  const seen = new Set();
  const kept = [];
  for (const record of records) {
    if (!seen.has(record.id)) {
      seen.add(record.id);
      kept.push(record);
    }
  }
  kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(kept));
});
"""


def main() -> None:
    # The judged text is the Node program itself, capped at 1000 chars.
    assert 1 <= len(CODE) <= 1000 and "process.stdin" in CODE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CODE)


if __name__ == "__main__":
    main()
