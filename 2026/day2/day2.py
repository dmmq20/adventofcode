def distance(str, ch, pos):
  if str[pos:][0] == ch:
    return len(str), pos

  dst = 0
  if str[pos:].find(ch) == -1:
    dst += len(str[pos:])
    pos = 0

  else:
    return str[pos:].find(ch), pos + str[pos:].find(ch)

  return dst + str.find(ch), str.find(ch)

def pt1(str):
  ans, pos = 0, 0
  for ch in str:
    dst, pos = distance("roygbv", ch, pos)
    ans += dst

  return ans

assert pt1("roygbv") == 11
assert pt1("vbgyor") == 30
assert pt1("vvvvvv") == 35
