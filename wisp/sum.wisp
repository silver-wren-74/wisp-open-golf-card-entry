var s = 0
var b = 0
for line in read_lines()? {
  let r = parse_int(line)
  if is_ok(r) { s = s + unwrap_or(r, 0) } else { b = b + 1 }
}
print(s, b)
