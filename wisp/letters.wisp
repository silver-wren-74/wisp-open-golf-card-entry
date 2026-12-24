let text = lower(read_input()?)
var counts = {}
for c in chars(text) {
  if c >= "a" and c <= "z" {
    counts = update(counts, c, 0, fn(v) { v + 1 })
  }
}
let alpha = sort_by(entries(counts), fn(r) { r[0] })
let rows = sort_by(alpha, fn(r) { 0 - r[1] })
for r in rows { print(r[0], r[1]) }
