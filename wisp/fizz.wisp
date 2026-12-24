let lines = read_lines()?
let n = unwrap_or(parse_int(lines[0]), 0)
var rules = []
for i in range(1, len(lines)) {
  let p = split(lines[i], " ")
  rules = rules + [[unwrap_or(parse_int(p[0]), 1), p[1]]]
}
for i in range(1, n + 1) {
  var out = ""
  for r in rules {
    if i % r[0] == 0 { out = out + r[1] }
  }
  if out == "" { print(i) } else { print(out) }
}
